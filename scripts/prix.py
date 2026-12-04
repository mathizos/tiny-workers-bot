#!/usr/bin/env python3
"""Demande à Higgsfield le prix d'un Reel pour chaque modèle candidat (config video.candidats).
Gratuit : utilise l'endpoint /estimate, ne génère rien."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generer_videos as g  # noqa: E402

cfg = json.loads((g.ROOT / "config.json").read_text(encoding="utf-8"))
key = g.credentials()
prompt = sorted(g.REELS.glob("[0-9][0-9][0-9]*"))[0].joinpath("prompt_video.txt").read_text(encoding="utf-8")
for name, params in cfg["video"]["candidats"].items():
    model = name.split("@")[0]
    try:
        est = g.call("POST", f"{g.API}/estimate/{model}", key, {"prompt": prompt, **params})
        price = est.get("usd")
        print(f"{name:48} " + (f"{float(price):.2f} $ par Reel" if price else
                                 f"tarif : {est.get('pricing_description') or est}"))
    except RuntimeError as e:
        print(f"{name:48} erreur : {e}")
