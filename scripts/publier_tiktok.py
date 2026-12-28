#!/usr/bin/env python3
"""Publie sur TikTok (via Buffer) les mêmes Reels qu'Instagram.

Règle :
  - les vidéos suivent l'ordre d'Instagram (date de publication Instagram) ;
  - 1 vidéo par jour au maximum, à l'heure de config.heures, tant que TikTok est en retard ;
  - jamais avant Instagram : une fois rattrapé, TikTok publie le même jour qu'Instagram.

Le compte TikTok doit être connecté dans Buffer (publish.buffer.com > Connect channel > TikTok).
Tant qu'il ne l'est pas, le script le signale et s'arrête sans erreur.

Secret facultatif : BUFFER_TIKTOK_CHANNEL_ID (si plusieurs comptes TikTok dans Buffer).
Suivi dans planning.json : clé "tiktok" de chaque Reel {statut, buffer_id, date, lien}.
"""
import datetime as dt
import json
import os
import subprocess
import sys
from zoneinfo import ZoneInfo

from publier import (deja_programme, CONFIG, PLANNING, REELS, BufferError, download, gql, load_json,  # noqa: E402
                     upload_video)

POST_Q = """query($id: PostId!) { post(input: {id: $id}) {
    id status dueAt sentAt externalLink error { message } } }"""


def find_tiktok(token):
    org_id = os.getenv("BUFFER_ORGANIZATION_ID")
    if not org_id:
        org_id = gql(token, "query { account { organizations { id } } }")["account"]["organizations"][0]["id"]
    channels = gql(token, """query($org: OrganizationId!) {
        channels(input: {organizationId: $org}) { id name service isDisconnected isQueuePaused } }""",
                   {"org": org_id})["channels"]
    wanted = os.getenv("BUFFER_TIKTOK_CHANNEL_ID")
    tt = [c for c in channels if c["service"] == "tiktok" and (not wanted or c["id"] == wanted)]
    if not tt:
        print("TikTok : aucun compte TikTok connecté dans Buffer (publish.buffer.com > Connect channel > "
              "TikTok). Rien à faire pour l'instant.")
        return org_id, None
    if len(tt) > 1:
        raise BufferError("Plusieurs comptes TikTok dans Buffer : ajoute le secret BUFFER_TIKTOK_CHANNEL_ID parmi "
                          + ", ".join(f"{c['name']}={c['id']}" for c in tt))
    ch = tt[0]
    if ch["isDisconnected"]:
        raise BufferError(f"TikTok @{ch['name']} est déconnecté de Buffer : reconnecte-le dans Buffer.")
    if ch["isQueuePaused"]:
        print(f"⚠ La file Buffer TikTok @{ch['name']} est en pause.")
    return org_id, ch


def create_tiktok(token, channel_id, caption, asset_id, due_utc, meta, cfg):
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
        "metadata": {"tiktok": {"isAiGenerated": cfg.get("contenu_ia", True)}},
    }})["createPost"]
    if data.get("message"):
        raise BufferError(data["message"])
    return data["post"]


def ig_date(r):
    return dt.datetime.fromisoformat(r["date"]) if r.get("date") else None


def run():
    essai = os.getenv("ESSAI") == "1" or "--essai" in sys.argv
    cfg = load_json(CONFIG, {})
    tz = ZoneInfo(cfg["fuseau"])
    now = dt.datetime.now(tz)
    planning = load_json(PLANNING, {"reels": []})
    token = os.getenv("BUFFER_TOKEN") or os.getenv("BUFFER_API_KEY")
    if not token:
        print("TikTok : pas de clé Buffer, rien à faire.")
        return []
    org_id, ch = find_tiktok(token)
    if not ch:
        return []
    print(f"Compte TikTok : @{ch['name']} ({ch['id']})")
    errors = []

    # 1. suivi des posts déjà programmés
    for r in planning["reels"]:
        t = r.get("tiktok") or {}
        if t.get("statut") != "programme":
            continue
        try:
            p = gql(token, POST_Q, {"id": t["buffer_id"]})["post"]
        except BufferError as e:
            print(f"  TikTok {r['numero']} : post illisible ({e})")
            continue
        if p["status"] == "sent":
            t.update(statut="publie", lien=p.get("externalLink"), publie_le=p.get("sentAt"))
            print(f"✔ TikTok {r['numero']} publié : {p.get('externalLink')}")
        elif p["status"] == "error":
            t.update(statut="erreur", erreur=(p.get("error") or {}).get("message", "erreur Buffer"))
            errors.append(f"TikTok {r['numero']} : publication échouée — {t['erreur']}")

    # 2. places libres -> Reels déjà sur Instagram (publiés ou programmés), dans l'ordre d'Instagram
    pending = [r for r in planning["reels"] if (r.get("tiktok") or {}).get("statut") == "programme"]
    places = cfg["places_buffer"] - len(pending)
    last = max([dt.datetime.fromisoformat(r["tiktok"]["date"]) for r in pending]
               + [now + dt.timedelta(minutes=cfg["marge_minutes"])])
    todo = sorted((r for r in planning["reels"] if r["statut"] in ("publie", "programme") and r.get("date")
                   and not r.get("tiktok")), key=ig_date)
    h, m = map(int, sorted(cfg["heures"])[0].split(":"))
    print(f"TikTok : {len(pending)} programmé(s), {max(places, 0)} place(s), {len(todo)} vidéo(s) à rattraper.")

    for r in todo:
        if places <= 0:
            break
        day = last.date()
        slot = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=tz)
        if slot <= last:
            slot += dt.timedelta(days=1)          # 1 par jour pendant le rattrapage
        slot = max(slot, ig_date(r).astimezone(tz))  # jamais avant Instagram
        folder = REELS / r["numero"]
        meta = load_json(folder / "meta.json", {})
        caption = meta["legende"].strip()
        due_utc = slot.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
        if essai:
            print(f"[ESSAI] TikTok {r['numero']} '{caption.splitlines()[0]}' -> {slot.isoformat()}")
        else:
            video = folder / "video.mp4"
            try:
                if not video.exists() and meta.get("video_github"):
                    subprocess.run(["gh", "release", "download", "videos", "-p", f"reel-{r['numero']}.mp4",
                                    "-O", str(video), "--clobber"], check=False, capture_output=True)
                if not video.exists() and meta.get("video_url"):
                    download(meta["video_url"], video)
                if not video.exists():
                    raise BufferError("vidéo introuvable (ni dans GitHub ni par son lien)")
                post = deja_programme(token, org_id, ch["id"], caption, due_utc)
                if post:
                    print(f"  TikTok {r['numero']} : déjà dans Buffer ({post['id']}), pas de second envoi.")
                else:
                    asset_id = upload_video(token, org_id, video)
                    post = create_tiktok(token, ch["id"], caption, asset_id, due_utc, meta, cfg)
                r["tiktok"] = {"statut": "programme", "buffer_id": post["id"], "date": slot.isoformat()}
                print(f"→ TikTok {r['numero']} programmé pour {slot.isoformat()} ({post['id']})")
            except BufferError as e:
                errors.append(f"TikTok {r['numero']} : {e}")
                print(f"✘ TikTok {r['numero']} : {e}", file=sys.stderr)
                break
        last = slot
        places -= 1

    if not essai:
        PLANNING.write_text(json.dumps(planning, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return errors


def main():
    try:
        errors = run()
    except BufferError as e:
        errors = [f"TikTok : {e}"]
    if errors:
        with open(os.getenv("RAPPORT_ERREURS", "/dev/null"), "a", encoding="utf-8") as f:
            f.write("\n".join(errors) + "\n")
        print("\nErreurs :\n- " + "\n- ".join(errors), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
