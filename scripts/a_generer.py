#!/usr/bin/env python3
"""Écrit A_GENERER.md : les prochains Reels qui attendent une vidéo, avec le prompt prêt
à coller dans Higgsfield (une vidéo Kling 3.0 de 15 s par Reel). C'est le seul fichier que
Muse a besoin de lire. Les prompts complets sont aussi dans reels/NNN/prompt_video.txt."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REELS = ROOT / "reels"
COMBIEN = 7  # une semaine d'avance au rythme de 1 Reel/jour

def prompt(folder, meta):
    """Le prompt complet (fiche de l'objet) est dans prompt_video.txt : on le donne tel quel, sans rien ajouter."""
    return (folder / "prompt_video.txt").read_text(encoding="utf-8").strip()


def main():
    planning = json.loads((ROOT / "planning.json").read_text(encoding="utf-8"))
    statut = {r["numero"]: r["statut"] for r in planning["reels"]}
    todo = []
    for d in sorted(p for p in REELS.glob("[0-9][0-9][0-9]*") if (p / "meta.json").exists()):
        meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
        if (meta.get("video_url") or meta.get("rate") or meta.get("video_github") or (meta.get("video_url_a") and meta.get("video_url_b"))
                or statut.get(d.name) in ("ecarte", "publie", "programme")):
            continue
        todo.append((d, meta))
    consignes = ROOT / "CONSIGNES_MUSE.md"
    out = ["# Vidéos à générer", ""]
    if consignes.exists():
        out += ["> **Consignes de Claude** (à lire à chaque session, elles priment sur MUSE.md) :", ">"]
        out += [f"> {l}" if l.strip() else ">" for l in consignes.read_text(encoding="utf-8").strip().splitlines()]
        out += [""]
    out += [
           "Fichier mis à jour automatiquement. Réglages Higgsfield pour chaque vidéo : "
           "**Kling 3.0 · 9:16 · 15 s · 1080p · son activé**.", "",
           "Une fois générée : ajouter une ligne `NNN lien-direct.mp4` à la fin de "
           "[liens_videos.txt](liens_videos.txt), puis *Commit changes*.", ""]
    if not todo:
        out.append("✅ Rien à générer pour l'instant.")
    for d, meta in todo[:COMBIEN]:
        out += [f"## {d.name} — {meta['objet']} ({meta['mode']})", "", "```", prompt(d, meta), "```", ""]
    (ROOT / "A_GENERER.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"A_GENERER.md : {min(len(todo), COMBIEN)} vidéo(s) à générer (sur {len(todo)} en attente).")


if __name__ == "__main__":
    main()
