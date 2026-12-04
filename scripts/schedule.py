#!/usr/bin/env python3
"""Envoie les posts "pending" de data/posts.json au planificateur Metricool.

Média : posts/<id>/video.mp4 s'il existe (publié en REEL), sinon posts/<id>/cover.jpg (POST).
Les médias sont servis via l'URL raw GitHub du repo (le repo doit être public),
ou via MEDIA_BASE_URL si tu héberges les fichiers ailleurs.

Variables d'environnement (secrets GitHub) :
  METRICOOL_TOKEN    jeton API (Metricool > Paramètres du compte > API)
  METRICOOL_USER_ID  ton userId Metricool
  METRICOOL_BLOG_ID  l'id de la "marque" (blogId) liée au compte Instagram
  MEDIA_BASE_URL     (optionnel) remplace l'URL raw GitHub
  DRY_RUN=1          affiche les requêtes sans les envoyer

⚠️ Endpoint et format basés sur l'API Metricool v2 (scheduler/posts) : à vérifier
dans la doc officielle de ton compte (app.metricool.com > API) avant la 1re mise en prod.
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "data" / "posts.json"
CONFIG = ROOT / "config.json"


def api(method, base, path, token, params, body=None):
    url = f"{base}{path}?{urllib.parse.urlencode(params)}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "X-Mc-Auth": token, "Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read().decode()
        return json.loads(raw) if raw else {}


def main():
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    posts = json.loads(POSTS.read_text(encoding="utf-8"))
    mc = cfg["metricool"]
    dry = os.getenv("DRY_RUN") == "1"
    token = os.getenv("METRICOOL_TOKEN", "")
    params = {"userId": os.getenv("METRICOOL_USER_ID", ""), "blogId": os.getenv("METRICOOL_BLOG_ID", "")}
    if not dry and not (token and all(params.values())):
        sys.exit("METRICOOL_TOKEN, METRICOOL_USER_ID et METRICOOL_BLOG_ID sont requis (ou DRY_RUN=1).")

    repo = os.getenv("GITHUB_REPOSITORY", cfg["github_repo"])
    media_base = os.getenv("MEDIA_BASE_URL") or \
        f"https://raw.githubusercontent.com/{repo}/{cfg['github_branch']}/posts"

    errors = 0
    for p in posts["posts"]:
        if p["status"] != "pending":
            continue
        folder = ROOT / "posts" / p["id"]
        is_reel = (folder / "video.mp4").exists()
        media_file = "video.mp4" if is_reel else "cover.jpg"
        media_url = f"{media_base}/{p['id']}/{media_file}"
        caption = (folder / "caption.txt").read_text(encoding="utf-8").strip()

        body = {
            "publicationDate": {"dateTime": p["publish_at"], "timezone": p["timezone"]},
            "text": caption,
            "providers": [{"network": mc["network"]}],
            "media": [media_url],
            "autoPublish": mc["auto_publish"],
            "draft": mc["draft"],
            "instagramData": {"type": "REEL" if is_reel else "POST", "showReelOnFeed": True},
        }
        if dry:
            print(f"[DRY_RUN] {p['id']}\n{json.dumps(body, ensure_ascii=False, indent=2)}\n")
            continue
        try:
            res = api("POST", mc["base_url"], "/v2/scheduler/posts", token, params, body)
            p["status"] = "scheduled"
            p["metricool_id"] = (res.get("data") or {}).get("id") or res.get("id")
            p["media_type"] = body["instagramData"]["type"]
            print(f"✔ planifié : {p['id']} ({p['publish_at']})")
        except urllib.error.HTTPError as e:
            errors += 1
            p["last_error"] = f"HTTP {e.code}: {e.read().decode()[:300]}"
            print(f"✘ {p['id']} : {p['last_error']}", file=sys.stderr)

    if not dry:
        POSTS.write_text(json.dumps(posts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
