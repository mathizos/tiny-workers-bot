#!/usr/bin/env python3
"""Génère les vidéos manquantes de la file avec l'API Higgsfield (Seedance 2.5).

Pour chaque reels/NNN/ sans video.mp4 (dans l'ordre), jusqu'à --max vidéos :
  1. envoie prompt_video.txt à Higgsfield (9:16, 10 s, 1080p, son généré) ;
  2. attend le résultat ;
  3. enregistre reels/NNN/video.mp4.
Le request_id et la clé d'idempotence sont notés dans meta.json : si l'exécution
est coupée, la suivante reprend la même génération au lieu d'en payer une deuxième.

Secret : HIGGSFIELD_KEY (la clé copiée dans Higgsfield, de la forme ID:SECRET)
         ou HIGGSFIELD_KEY_ID + HIGGSFIELD_KEY_SECRET.
Doc : https://docs.higgsfield.ai/docs/models/seedance-2-5/text-to-video.md

Usage : python scripts/generer_videos.py --max 1
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REELS = ROOT / "reels"
CONFIG = ROOT / "config.json"
API = "https://api.higgsfield.ai"
TERMINAL_FAIL = {"failed", "nsfw", "canceled"}


def credentials():
    key = os.getenv("HIGGSFIELD_KEY", "").strip()
    if not key and os.getenv("HIGGSFIELD_KEY_ID") and os.getenv("HIGGSFIELD_KEY_SECRET"):
        key = f"{os.environ['HIGGSFIELD_KEY_ID'].strip()}:{os.environ['HIGGSFIELD_KEY_SECRET'].strip()}"
    if not key:
        sys.exit("Secret HIGGSFIELD_KEY manquant (GitHub > Settings > Secrets and variables > Actions).")
    if ":" not in key:
        sys.exit("HIGGSFIELD_KEY doit être la clé complète copiée dans Higgsfield (forme ID:SECRET).")
    return key


def call(method, url, key, body=None, extra=None):
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Key {key}", "Content-Type": "application/json",
                                          "Accept": "application/json", **(extra or {})})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code} : {e.read().decode()[:400]}") from None


SHOT_STYLE = ("Photorealistic tilt-shift macro, vertical 9:16. Tiny 2 cm miniature workers in orange coveralls "
              "and white hard hats on a grey metal workbench. No human hands or full-size people. ")


def shots_from_prompt(text, total):
    """Découpe prompt_video.txt (lignes 'SHOT n: ...') en plans Kling : 1 à 6 plans, durées qui somment à total."""
    shots = [line.split(":", 1)[1].strip() for line in text.splitlines()
             if line.upper().startswith("SHOT") and ":" in line][:6]
    if not shots:
        return []
    n = len(shots)
    durations = [total // n] * n
    order = [n - 1, 0] + list(range(1, n - 1))  # le surplus va d'abord au plan final (révélation) puis au 1er
    for i in range(total - sum(durations)):
        durations[order[i % n]] += 1
    return [{"prompt": (SHOT_STYLE + s)[:512], "duration": d} for s, d in zip(shots, durations)]


def build_body(folder, cfg):
    text = (folder / "prompt_video.txt").read_text(encoding="utf-8").strip()
    params = dict(cfg["video"]["parametres"])
    body = {"prompt": text[:2500], **params}
    if params.get("multi_shots"):
        shots = shots_from_prompt(text, int(params.get("duration", 10)))
        if shots:
            body["multi_prompt"] = shots
        else:
            body["multi_shots"] = False
    return body


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def generate(folder, cfg, key, max_wait):
    meta_path = folder / "meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    gen = meta.setdefault("generation", {})
    model = cfg["video"]["modele"]

    if not gen.get("request_id"):
        gen["idempotency_key"] = gen.get("idempotency_key") or str(uuid.uuid4())
        save(meta_path, meta)  # clé notée AVANT l'envoi : un nouvel essai ne paiera pas deux fois
        body = build_body(folder, cfg)
        try:
            est = call("POST", f"{API}/estimate/{model}", key, body)
            gen["cout_estime_usd"] = est.get("usd")
            print(f"  prix estimé par Higgsfield : {est.get('usd') or est.get('pricing_description') or est} $")
        except RuntimeError as e:
            print(f"  (estimation du prix indisponible : {e})")
        res = call("POST", f"{API}/{model}", key, body, {"Idempotency-Key": gen["idempotency_key"]})
        gen.update(request_id=res["request_id"], modele=model, statut=res.get("status"))
        save(meta_path, meta)
        print(f"  envoyé à Higgsfield ({model}), request_id {res['request_id']}")

    status_url = f"{API}/requests/{gen['request_id']}/status"
    wait, start = 10, time.time()
    while True:
        res = call("GET", status_url, key)
        st = res.get("status")
        if st == "completed":
            break
        if st in TERMINAL_FAIL:
            gen.update(statut=st, request_id=None, idempotency_key=None)  # le prochain essai repart de zéro
            save(meta_path, meta)
            detail = res.get("error") or res.get("detail") or json.dumps(res)[:400]
            raise RuntimeError(f"génération {st} : {detail}" + (" (contenu refusé par le filtre)" if st == "nsfw" else ""))
        if time.time() - start > max_wait:
            gen["statut"] = st
            save(meta_path, meta)
            raise TimeoutError(f"toujours '{st}' après {max_wait // 60} min : reprise à la prochaine exécution")
        time.sleep(wait)
        wait = min(wait * 1.5, 30)

    url = (res.get("video") or {}).get("url") or ((res.get("videos") or [{}])[0]).get("url")
    if not url:
        raise RuntimeError(f"réponse sans vidéo : {json.dumps(res)[:300]}")
    tmp = folder / "video.part"
    with urllib.request.urlopen(url, timeout=300) as r, open(tmp, "wb") as f:
        f.write(r.read())
    tmp.rename(folder / "video.mp4")
    gen.update(statut="completed", genere_le=time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()))
    save(meta_path, meta)
    print(f"  ✔ video.mp4 enregistrée ({(folder / 'video.mp4').stat().st_size // 1024} Ko)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=None, help="vidéos à générer (défaut : config video.par_execution)")
    args = ap.parse_args()
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    n = cfg["video"]["par_execution"] if args.max is None else args.max
    todo = [d for d in sorted(REELS.glob("[0-9][0-9][0-9]*"))
            if (d / "meta.json").exists() and (d / "prompt_video.txt").exists() and not (d / "video.mp4").exists()]
    if n <= 0 or not todo:
        print(f"Génération vidéo : rien à faire ({len(todo)} Reel(s) sans vidéo, max {n}).")
        return
    key = credentials()
    errors = []
    for d in todo[:n]:
        print(f"Reel {d.name} :")
        try:
            generate(d, cfg, key, cfg["video"]["attente_max_s"])
        except (RuntimeError, TimeoutError) as e:
            errors.append(f"{d.name} : {e}")
            print(f"  ✘ {e}", file=sys.stderr)
    if errors:
        with open(os.getenv("RAPPORT_ERREURS", "/dev/null"), "a", encoding="utf-8") as f:
            f.write("Génération vidéo (Higgsfield) :\n" + "\n".join(errors) + "\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
