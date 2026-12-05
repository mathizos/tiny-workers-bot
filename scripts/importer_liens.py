#!/usr/bin/env python3
"""Lit liens_videos.txt (une ligne « NNNA https://…mp4 » / « NNNB … » par vidéo, écrite par Muse ;
« NNN … » pour une vidéo d'un seul morceau) et enregistre chaque lien dans reels/NNN/meta.json
(video_url_a, video_url_b ou video_url).
Les lignes déjà prises en compte sont ignorées ; les lignes invalides sont signalées."""
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINE = re.compile(r"^\s*(\d{1,3})([ABab]?)\s+(https://\S+)\s*$")


def main():
    path = ROOT / "liens_videos.txt"
    if not path.exists():
        return
    added, errors = 0, []
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        m = LINE.match(raw)
        if not m:
            errors.append(f"ligne {n} illisible : « {raw.strip()[:80]} » (format attendu : 003A https://…mp4)")
            continue
        num, part, url = m.group(1).zfill(3), m.group(2).lower(), m.group(3)
        key = f"video_url_{part}" if part else "video_url"
        meta_path = ROOT / "reels" / num / "meta.json"
        if not meta_path.exists():
            errors.append(f"ligne {n} : le Reel {num} n'existe pas")
            continue
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        if meta.get(key) == url or meta.get("video_github"):
            continue
        meta[key] = url
        meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        added += 1
        print(f"+ Reel {num}{part.upper()} : lien enregistré")
    print(f"Liens importés : {added}.")
    if errors:
        with open(os.getenv("RAPPORT_ERREURS", "/dev/null"), "a", encoding="utf-8") as f:
            f.write("liens_videos.txt :\n" + "\n".join(errors) + "\n")
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
