#!/usr/bin/env python3
"""Associe un lien de vidéo (générée à la main, par Muse, etc.) à un Reel de la file.
Usage : python scripts/ajouter_video.py 002 "https://...mp4"
Le workflow téléchargera la vidéo juste avant de l'envoyer à Buffer."""
import json
import sys
from pathlib import Path

num, url = sys.argv[1].zfill(3), sys.argv[2]
meta_path = Path(__file__).resolve().parent.parent / "reels" / num / "meta.json"
meta = json.loads(meta_path.read_text(encoding="utf-8"))
meta["video_url"] = url
meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Reel {num} : lien vidéo enregistré.")
