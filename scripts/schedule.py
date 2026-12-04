#!/usr/bin/env python3
"""Envoie les posts "pending" de data/posts.json à Buffer (API GraphQL).

File d'attente glissante : on n'envoie jamais plus de `max_queue` posts à venir
(Buffer gratuit = 10 posts max en file par canal). Le workflow tourne chaque jour,
donc la file se recharge au fur et à mesure des publications.

Média : posts/<id>/video.mp4 s'il existe (REEL), sinon posts/<id>/cover.jpg (POST),
servi via l'URL raw GitHub du repo public (ou MEDIA_BASE_URL).

Secrets : BUFFER_TOKEN, BUFFER_CHANNEL_ID
DRY_RUN=1 : affiche les requêtes sans rien envoyer

⚠️ Format d'API reconstitué sans accès à la doc officielle : tester en DRY_RUN
puis avec UN seul post réel avant de laisser tourner.
"""
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "data" / "posts.json"
CONFIG = ROOT / "config.json"


def http(method, url, headers, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Content-Type": "application/json", "Accept": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=60) as r:
        raw = r.read().decode()
        return json.loads(raw) if raw else {}


# ---------- Buffer (API GraphQL) ----------
BUFFER_MUTATION = """
mutation CreatePost($input: CreatePostInput!) {
  createPost(input: $input) {
    ... on PostActionSuccess { post { id dueAt status } }
    ... on MutationError { message }
  }
}"""


def buffer_body(cfg, p, caption, media_url, is_reel):
    tz = ZoneInfo(p["timezone"])
    due = dt.datetime.fromisoformat(p["publish_at"]).replace(tzinfo=tz).astimezone(dt.timezone.utc)
    asset = {"video": {"url": media_url}} if is_reel else {"image": {"url": media_url}}
    return {"query": BUFFER_MUTATION, "variables": {"input": {
        "channelId": os.getenv("BUFFER_CHANNEL_ID", "<BUFFER_CHANNEL_ID>"),
        "text": caption,
        "schedulingType": "automatic",
        "mode": "customScheduled",
        "dueAt": due.isoformat().replace("+00:00", "Z"),
        "assets": [asset],
        "metadata": {"instagram": {"type": "reel" if is_reel else "post",
                                   "shouldShareToFeed": cfg["buffer"]["auto_share_reel_to_feed"]}},
    }}}


def buffer_send(cfg, body):
    res = http("POST", cfg["buffer"]["api_url"], {"Authorization": f"Bearer {os.environ['BUFFER_TOKEN']}"}, body)
    if res.get("errors"):
        raise RuntimeError(json.dumps(res["errors"])[:300])
    out = (res.get("data") or {}).get("createPost") or {}
    if out.get("message"):
        raise RuntimeError(out["message"])
    return (out.get("post") or {}).get("id")


def main():
    cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    posts = json.loads(POSTS.read_text(encoding="utf-8"))
    dry = os.getenv("DRY_RUN") == "1"
    missing = [v for v in ("BUFFER_TOKEN", "BUFFER_CHANNEL_ID") if not os.getenv(v)]
    if not dry and missing:
        sys.exit(f"Secrets manquants : {', '.join(missing)} (ou DRY_RUN=1).")

    now = dt.datetime.now(ZoneInfo(cfg["timezone"])).replace(tzinfo=None).isoformat(timespec="seconds")
    future = sorted((p for p in posts["posts"] if p["publish_at"] > now), key=lambda p: p["publish_at"])
    in_queue = sum(p["status"] == "scheduled" for p in future)
    room = max(0, cfg["max_queue"] - in_queue)
    todo = [p for p in future if p["status"] == "pending"][:room]
    print(f"Buffer : {in_queue} en file, place pour {room}, {len(todo)} à envoyer.")

    repo = os.getenv("GITHUB_REPOSITORY", cfg["github_repo"])
    media_base = os.getenv("MEDIA_BASE_URL") or \
        f"https://raw.githubusercontent.com/{repo}/{cfg['github_branch']}/posts"

    errors = 0
    for p in todo:
        folder = ROOT / "posts" / p["id"]
        is_reel = (folder / "video.mp4").exists()
        media_url = f"{media_base}/{p['id']}/{'video.mp4' if is_reel else 'cover.jpg'}"
        caption = (folder / "caption.txt").read_text(encoding="utf-8").strip()
        body = buffer_body(cfg, p, caption, media_url, is_reel)
        if dry:
            print(f"[DRY_RUN] {p['id']}\n{json.dumps(body, ensure_ascii=False, indent=2)}\n")
            continue
        try:
            p["buffer_id"] = buffer_send(cfg, body)
            p.update(status="scheduled", media_type="REEL" if is_reel else "POST")
            p.pop("last_error", None)
            print(f"✔ planifié : {p['id']} ({p['publish_at']})")
        except (urllib.error.HTTPError, RuntimeError, KeyError) as e:
            errors += 1
            detail = e.read().decode()[:300] if isinstance(e, urllib.error.HTTPError) else str(e)
            p["last_error"] = detail
            print(f"✘ {p['id']} : {detail}", file=sys.stderr)

    # posts dont la date est passée → publiés par Buffer
    for p in posts["posts"]:
        if p["status"] == "scheduled" and p["publish_at"] <= now:
            p["status"] = "published"

    if not dry:
        POSTS.write_text(json.dumps(posts, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
