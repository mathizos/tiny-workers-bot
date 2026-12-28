#!/usr/bin/env python3
"""Remplit la file Buffer à partir de la file de Reels du dépôt (règle des 10 places).

Chaque exécution :
  1. demande à Buffer combien de publications sont programmées sur le compte Instagram ;
  2. note dans planning.json celles qui sont publiées (avec leur lien) ou en erreur ;
  3. tant qu'il reste une place, programme le Reel suivant de la file, au créneau
     qui suit le dernier programmé (jamais de doublon : vérifié dans planning.json ET dans Buffer).

La vidéo est envoyée directement à Buffer (service d'upload tus) : aucun hébergeur
externe, le dépôt peut rester privé.

Secrets (GitHub > Settings > Secrets and variables > Actions) :
  BUFFER_TOKEN          clé d'API Buffer (obligatoire)
  BUFFER_CHANNEL_ID     id du compte Instagram dans Buffer (facultatif si un seul Instagram)
  BUFFER_ORGANIZATION_ID  (facultatif si une seule organisation)

Mode essai : ESSAI=1 (ou --essai) -> lit Buffer si la clé est là, mais n'envoie rien
et ne modifie pas planning.json.

Doc : https://developers.buffer.com (createPost, posts, channels, Hosting Media).
"""
import base64
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generer_videos  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config.json"
PLANNING = ROOT / "planning.json"
REELS = ROOT / "reels"
API = "https://api.buffer.com"
UPLOADS = "https://uploads.buffer.com/uploads"


class BufferError(Exception):
    pass


# ---------------------------------------------------------------- API Buffer
def _request(url, data, headers):
    req = urllib.request.Request(url, data=data, method="POST", headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            raw = r.read().decode()
            return r.status, (json.loads(raw) if raw.strip().startswith("{") else raw)
    except urllib.error.HTTPError as e:
        raise BufferError(f"HTTP {e.code} sur {url} : {e.read().decode()[:400]}") from None


def gql(token, query, variables=None):
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    _, res = _request(API, body, {"Authorization": f"Bearer {token}",
                                  "Content-Type": "application/json"})
    if res.get("errors"):
        raise BufferError("GraphQL : " + "; ".join(e.get("message", "?") for e in res["errors"]))
    return res["data"]


def find_target(token):
    """Organisation + compte Instagram (auto si un seul, sinon via les secrets)."""
    org_id = os.getenv("BUFFER_ORGANIZATION_ID")
    if not org_id:
        orgs = gql(token, "query { account { organizations { id name } } }")["account"]["organizations"]
        if len(orgs) != 1:
            raise BufferError("Plusieurs organisations Buffer : ajoute le secret BUFFER_ORGANIZATION_ID parmi "
                              + ", ".join(f"{o['name']}={o['id']}" for o in orgs))
        org_id = orgs[0]["id"]
    channels = gql(token, """query($org: OrganizationId!) {
        channels(input: {organizationId: $org}) { id name service type isDisconnected isQueuePaused } }""",
                   {"org": org_id})["channels"]
    wanted = os.getenv("BUFFER_CHANNEL_ID")
    insta = [c for c in channels if c["service"] == "instagram" and (not wanted or c["id"] == wanted)]
    if not channels:
        raise BufferError("Aucun compte n'est connecté dans Buffer : connecte le compte Instagram "
                          "(professionnel) sur publish.buffer.com > Connect channel.")
    if len(insta) != 1:
        raise BufferError("Compte Instagram introuvable ou ambigu dans Buffer. Comptes : "
                          + ", ".join(f"{c['service']}:{c['name']}={c['id']}" for c in channels)
                          + " (ajoute le secret BUFFER_CHANNEL_ID)")
    ch = insta[0]
    if ch["type"] == "profile":
        raise BufferError(f"@{ch['name']} est un profil Instagram personnel : Buffer ne peut pas publier "
                          "automatiquement. Passe le compte en professionnel (ou créateur) et reconnecte-le.")
    if ch["isDisconnected"]:
        raise BufferError(f"@{ch['name']} est déconnecté de Buffer : reconnecte-le dans Buffer.")
    if ch["isQueuePaused"]:
        print(f"⚠ La file Buffer de @{ch['name']} est en pause : rien ne sera publié tant qu'elle l'est.")
    return org_id, ch


POSTS_Q = """query($input: PostsInput!) {
  posts(first: 100, input: $input) {
    edges { node { id text dueAt sentAt status externalLink error { message } } } } }"""


def list_posts(token, org_id, channel_id, statuses, since=None):
    flt = {"channelIds": [channel_id], "status": statuses}
    if since:
        flt["dueAt"] = {"start": since}
    data = gql(token, POSTS_Q, {"input": {"organizationId": org_id, "filter": flt,
                                          "sort": [{"field": "dueAt", "direction": "asc"}]}})
    return [e["node"] for e in (data["posts"]["edges"] or [])]


def deja_programme(token, org_id, channel_id, caption, due_utc):
    """Anti-doublon : si Buffer a DÉJÀ un post en attente avec la même légende au même instant sur ce canal
    (cas d'une exécution précédente dont le planning n'a pas pu être enregistré), on le reprend au lieu d'en créer un second."""
    cible = dt.datetime.fromisoformat(due_utc.replace("Z", "+00:00"))
    for p in list_posts(token, org_id, channel_id, ["scheduled", "sending", "needs_approval"]):
        if (p.get("text") or "").strip() == caption.strip() and p.get("dueAt") \
                and dt.datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")) == cible:
            return p
    return None


def upload_video(token, org_id, path):
    size = path.stat().st_size
    if size > 100 * 1024 * 1024:
        raise BufferError(f"{path} dépasse 100 Mo (limite d'un envoi en une requête).")
    b64 = lambda s: base64.b64encode(s.encode()).decode()
    status, asset = _request(UPLOADS, path.read_bytes(), {
        "Authorization": f"Bearer {token}", "Tus-Resumable": "1.0.0",
        "Content-Type": "application/offset+octet-stream", "Upload-Length": str(size),
        "Upload-Metadata": f"filename {b64(path.parent.name + '.mp4')},organizationId {b64(org_id)}"})
    if not isinstance(asset, dict) or "id" not in asset:
        raise BufferError(f"Réponse d'upload inattendue ({status}) : {str(asset)[:200]}")
    wait = 5
    while asset.get("status") == "processing":  # normalement "ready" directement
        time.sleep(wait)
        wait = min(wait * 2, 60)
        nodes = gql(token, """query($org: OrganizationId!, $ids: [AssetId!]!) {
            assets(input: {organizationId: $org, ids: $ids}) { edges { node { id status } } } }""",
                    {"org": org_id, "ids": [asset["id"]]})["assets"]["edges"]
        asset = nodes[0]["node"] if nodes else {"id": asset["id"], "status": "failed"}
    if asset.get("status") != "ready":
        raise BufferError(f"Buffer n'a pas pu traiter la vidéo {path} (statut {asset.get('status')}).")
    return asset["id"]


def create_reel(token, channel_id, caption, asset_id, due_utc, meta, cfg):
    data = gql(token, """mutation($input: CreatePostInput!) {
      createPost(input: $input) {
        ... on PostActionSuccess { post { id dueAt status } }
        ... on MutationError { message } } }""", {"input": {
        "channelId": channel_id,
        "text": caption,
        "schedulingType": "automatic",
        "mode": "customScheduled",
        "dueAt": due_utc,
        "assets": [{"video": {"id": asset_id,
                              "metadata": {"thumbnailOffset": int(meta.get("couverture_ms", 0))}}}],
        "metadata": {"instagram": {"type": "reel", "shouldShareToFeed": True,
                                   "isAiGenerated": cfg.get("contenu_ia", True)}},
    }})["createPost"]
    if data.get("message"):
        raise BufferError(data["message"])
    return data["post"]


def download(url, dest):
    """Vidéo fournie par lien (générée à la main / par un assistant) -> fichier local."""
    part = dest.with_suffix(".part")
    req = urllib.request.Request(url, headers={"User-Agent": "tiny-workers-bot"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r, open(part, "wb") as f:
            f.write(r.read())
    except urllib.error.URLError as e:
        raise BufferError(f"Lien vidéo inaccessible ({url[:80]}…) : {e}. Le lien a peut-être expiré.") from None
    if part.stat().st_size < 100_000:
        raise BufferError("Le lien vidéo ne renvoie pas une vidéo (fichier trop petit) : vérifie le lien.")
    part.rename(dest)


# ------------------------------------------------------------------ planning
def load_json(p, default):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def norm(text):
    return " ".join((text or "").split())


def jours_pour(day, cfg):
    """Jours de publication (0 = lundi) en vigueur à cette date : config.rythme (périodes) sinon config.jours."""
    jours = cfg.get("jours", list(range(7)))
    for p in sorted(cfg.get("rythme", []), key=lambda p: p["depuis"]):
        if day.isoformat() >= p["depuis"]:
            jours = p["jours"]
    return jours


def next_slot(after_local, cfg):
    """Premier créneau de config.publish_times strictement après after_local (heure locale)."""
    day = after_local.date()
    for _ in range(400):
        if day.weekday() in jours_pour(day, cfg):
            for hm in sorted(cfg["heures"]):
                h, m = map(int, hm.split(":"))
                slot = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=after_local.tzinfo)
                if slot > after_local:
                    return slot
        day += dt.timedelta(days=1)
    raise RuntimeError("Aucun créneau trouvé : vérifie 'heures' et 'jours' dans config.json")


def main():
    try:
        run()
    except BufferError as e:
        with open(os.getenv("RAPPORT_ERREURS", "/dev/null"), "a", encoding="utf-8") as f:
            f.write(str(e) + "\n")
        print(f"\n✘ {e}", file=sys.stderr)
        sys.exit(1)


def run():
    essai = os.getenv("ESSAI") == "1" or "--essai" in sys.argv
    cfg = load_json(CONFIG, {})
    tz = ZoneInfo(cfg["fuseau"])
    now = dt.datetime.now(tz)
    planning = load_json(PLANNING, {"reels": []})
    by_num = {r["numero"]: r for r in planning["reels"]}
    token = os.getenv("BUFFER_TOKEN") or os.getenv("BUFFER_API_KEY")
    errors = []

    # Reels de la file : un dossier reels/NNN avec meta.json ; "en_file" dès que video.mp4 est là
    for d in sorted(p for p in REELS.glob("[0-9][0-9][0-9]*") if (p / "meta.json").exists()):
        r = by_num.setdefault(d.name, {"numero": d.name, "statut": "attente_video"})
        if r not in planning["reels"]:
            planning["reels"].append(r)
        m = load_json(d / "meta.json", {})
        has_url = bool(m.get("video_url") or m.get("video_github"))
        if r["statut"] == "attente_video" and m.get("rate") and not has_url:
            r.update(statut="ecarte", note=f"raté par Muse : {m['rate']}")
        if r["statut"] == "attente_video" and ((d / "video.mp4").exists() or has_url or cfg["video"]["actif"]):
            r["statut"] = "en_file"  # vidéo déposée, ou générée juste avant l'envoi à Buffer
    planning["reels"].sort(key=lambda r: r["numero"])

    if not token:
        if not essai:
            sys.exit("Secret BUFFER_TOKEN manquant (GitHub > Settings > Secrets and variables > Actions).")
        print("ESSAI sans clé Buffer : on suppose une file Buffer vide.")
        org_id, channel, scheduled = "ORG", {"id": "CHANNEL", "name": "?"}, []
    else:
        org_id, channel = find_target(token)
        print(f"Compte Instagram : @{channel['name']} ({channel['id']})")
        # 0. nettoyage ponctuel : ids listés dans buffer_a_supprimer.txt
        purge = ROOT / "buffer_a_supprimer.txt"
        if purge.exists():
            for pid in purge.read_text().split():
                if essai:
                    print(f"[ESSAI] supprimerait le post Buffer {pid}")
                    continue
                try:
                    gql(token, "mutation($id: PostId!) { deletePost(input: {id: $id}) { __typename } }", {"id": pid})
                    print(f"Post Buffer {pid} supprimé.")
                except BufferError as e:
                    print(f"Post Buffer {pid} non supprimé : {e}")

        # 0 bis. rythme modifié dans config.json : les posts à venir hors calendrier sont retirés de Buffer
        #        puis reprogrammés dans l'ordre aux bons créneaux (étape 3)
        prog = sorted((r for r in planning["reels"] if r["statut"] == "programme" and r.get("date")),
                      key=lambda r: r["date"])
        bad = next((r for r in prog if dt.datetime.fromisoformat(r["date"]) > now + dt.timedelta(hours=1)
                    and dt.datetime.fromisoformat(r["date"]).weekday()
                    not in jours_pour(dt.datetime.fromisoformat(r["date"]).date(), cfg)), None)
        if bad:
            for r in [r for r in prog if r["date"] >= bad["date"]]:
                if essai:
                    print(f"[ESSAI] {r['numero']} ({r['date'][:10]}) serait reprogrammé selon le nouveau rythme")
                    continue
                try:
                    gql(token, "mutation($id: PostId!) { deletePost(input: {id: $id}) { __typename } }",
                        {"id": r["buffer_id"]})
                except BufferError as e:
                    print(f"  {r['numero']} : suppression Buffer impossible ({e})")
                    continue
                print(f"↺ {r['numero']} retiré du {r['date'][:10]}, reprogrammé selon le nouveau rythme")
                for k in ("buffer_id", "date"):
                    r.pop(k, None)
                r["statut"] = "en_file"

        # 1. combien de publications programmées ?
        scheduled = list_posts(token, org_id, channel["id"], ["scheduled", "sending", "needs_approval"])
        print(f"Liste Buffer : {len(scheduled)} post(s) en attente.")

        # 2. publiés / erreurs
        sched_ids = {p["id"] for p in scheduled}
        watching = [r for r in planning["reels"] if r["statut"] == "programme" and r.get("buffer_id")
                    and r["buffer_id"] not in sched_ids]
        if watching:
            since = (min(dt.datetime.fromisoformat(r["date"]) for r in watching)
                     - dt.timedelta(days=1)).astimezone(dt.timezone.utc).isoformat()
            done = {p["id"]: p for p in list_posts(token, org_id, channel["id"], ["sent", "error"], since)}
            for r in watching:
                p = done.get(r["buffer_id"])
                if p and p["status"] == "sent":
                    r.update(statut="publie", lien_instagram=p.get("externalLink"), publie_le=p.get("sentAt"))
                    print(f"✔ {r['numero']} publié : {p.get('externalLink')}")
                elif p and p["status"] == "error":
                    r.update(statut="erreur", erreur=(p.get("error") or {}).get("message", "erreur Buffer"))
                    errors.append(f"{r['numero']} : publication échouée — {r['erreur']}")
                else:
                    try:  # pas dans les listes : on interroge le post lui-même
                        p = gql(token, """query($id: PostId!) { post(input: {id: $id}) {
                            id text status dueAt sentAt externalLink error { message } } }""",
                                {"id": r["buffer_id"]})["post"]
                        print(f"  {r['numero']} : état réel dans Buffer = {json.dumps(p, ensure_ascii=False)}")
                    except BufferError as e:
                        print(f"  {r['numero']} : post {r['buffer_id']} illisible ({e})")
                        p = None
                    if p and p.get("status") in ("scheduled", "sending", "needs_approval"):
                        scheduled.append(p)
                        continue
                    if p and p.get("status") == "sent":
                        r.update(statut="publie", lien_instagram=p.get("externalLink"), publie_le=p.get("sentAt"))
                        continue
                    detail = f"statut {p['status']}" + (f", {p['error']['message']}" if p.get("error") else "") if p else "supprimé ?"
                    r.update(statut="erreur", erreur=f"Introuvable dans la file Buffer ({detail})")
                    errors.append(f"{r['numero']} : {r['erreur']}")

    # 3. places libres -> Reels suivants
    places = cfg["places_buffer"] - len(scheduled)
    print(f"Buffer : {len(scheduled)} programmé(s), {max(places, 0)} place(s) libre(s).")
    last = max([dt.datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")).astimezone(tz) for p in scheduled]
               + [dt.datetime.fromisoformat(r["date"]) for r in planning["reels"] if r["statut"] == "programme"]
               + [now + dt.timedelta(minutes=cfg["marge_minutes"])])
    buffer_texts = {norm(p["text"]): p for p in scheduled}

    for r in [r for r in planning["reels"] if r["statut"] == "en_file"]:
        if places <= 0:
            break
        folder = REELS / r["numero"]
        meta = load_json(folder / "meta.json", {})
        caption = meta["legende"].strip()

        # 4. jamais de doublon
        twin = buffer_texts.get(norm(caption))
        if twin:
            r.update(statut="programme", buffer_id=twin["id"],
                     date=dt.datetime.fromisoformat(twin["dueAt"].replace("Z", "+00:00")).astimezone(tz).isoformat())
            print(f"= {r['numero']} déjà dans Buffer, rattaché ({twin['id']}).")
            continue

        slot = next_slot(last, cfg)
        due_utc = slot.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
        video = folder / "video.mp4"
        if essai:
            if not video.exists():
                print(f"[ESSAI] {r['numero']} : la vidéo serait " + ("récupérée depuis GitHub" if meta.get("video_github")
                      else "téléchargée depuis son lien" if meta.get("video_url") else "générée par Higgsfield"))
            print(f"[ESSAI] {r['numero']} '{caption.splitlines()[0]}' -> {slot.isoformat()} "
                  f"(vidéo {folder / 'video.mp4'}, couverture à {meta.get('couverture_ms', 0)} ms)")
        else:
            try:
                if not video.exists() and meta.get("video_github"):
                    print(f"Récupération de la vidéo {r['numero']} depuis GitHub…")
                    import subprocess
                    subprocess.run(["gh", "release", "download", "videos", "-p", f"reel-{r['numero']}.mp4",
                                    "-O", str(video), "--clobber"], check=False, capture_output=True)
                if not video.exists() and meta.get("video_url"):
                    print(f"Téléchargement de la vidéo {r['numero']} depuis son lien…")
                    download(meta["video_url"], video)
                if not video.exists():
                    print(f"Génération de la vidéo {r['numero']} (Higgsfield)…")
                    try:
                        generer_videos.generate(folder, cfg, generer_videos.credentials(),
                                                cfg["video"]["attente_max_s"])
                    except (RuntimeError, TimeoutError) as e:
                        r["erreur"] = f"Génération vidéo : {e}"  # reste en file : nouvel essai demain
                        errors.append(f"{r['numero']} : génération vidéo — {e}")
                        print(f"✘ {r['numero']} : {e}", file=sys.stderr)
                        break
                post = deja_programme(token, org_id, channel["id"], caption, due_utc)
                if post:
                    print(f"  {r['numero']} : déjà dans Buffer ({post['id']}), pas de second envoi.")
                else:
                    asset_id = upload_video(token, org_id, video)
                    post = create_reel(token, channel["id"], caption, asset_id, due_utc, meta, cfg)
                r.update(statut="programme", buffer_id=post["id"], date=slot.isoformat())
                r.pop("erreur", None)
                print(f"→ {r['numero']} programmé pour {slot.isoformat()} ({post['id']})")
            except BufferError as e:
                r.update(statut="erreur", erreur=str(e)[:500])
                errors.append(f"{r['numero']} : {e}")
                print(f"✘ {r['numero']} : {e}", file=sys.stderr)
                break  # on s'arrête : inutile d'enchaîner les échecs
        last = slot
        places -= 1

    waiting = [r["numero"] for r in planning["reels"] if r["statut"] == "attente_video"]
    queued = sum(r["statut"] == "en_file" for r in planning["reels"])
    print(f"File du dépôt : {queued} Reel(s) prêts" + (f", {len(waiting)} sans vidéo ({', '.join(waiting)})"
                                                    if waiting else "") + ".")
    if queued == 0 and places > 0:
        print("La file est vide : ajoute des Reels dans reels/ (python scripts/preparer.py).")

    if not essai:
        PLANNING.write_text(json.dumps(planning, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if errors:
        with open(os.getenv("RAPPORT_ERREURS", "/dev/null"), "a", encoding="utf-8") as f:
            f.write("\n".join(errors) + "\n")
        print("\nErreurs :\n- " + "\n- ".join(errors), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
