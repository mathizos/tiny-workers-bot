#!/usr/bin/env python3
"""Écrit A_GENERER.md : les prochains Reels qui attendent une vidéo, avec le prompt prêt
à coller dans Higgsfield (une vidéo Kling 3.0 de 15 s par Reel). C'est le seul fichier que
Muse a besoin de lire. Les prompts complets sont aussi dans reels/NNN/prompt_video.txt."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REELS = ROOT / "reels"
COMBIEN = 7  # une semaine d'avance au rythme de 1 Reel/jour

STYLE = ("Photorealistic tilt-shift macro video, vertical 9:16, shallow depth of field, soft cool workshop light. "
         "Dozens of tiny realistic miniature workers in orange coveralls with reflective stripes and white hard hats, "
         "on a grey brushed-metal workbench with screw holes, around a real everyday-size {obj}. "
         "Quick cuts between shots, smooth slow camera moves.")
SCALE = ("Strict scale in every shot: each worker is 2 cm tall, like a coin standing on edge; the {obj} is its real size "
         "and towers over them. Workers and the {obj} never change size.")
SOUND = {"cleaning": "pressure-washer spray, scrubbing, water", "build": "hammering, drilling, welding sparks",
         "rescue": "sirens, winches, ropes creaking", "transformation": "sanding, spray painting, polishing",
         "repair": "grinders, drills, hammer taps, sanding"}


def prompt(folder, meta):
    shots = [l.split(":", 1)[1].strip() for l in (folder / "prompt_video.txt").read_text(encoding="utf-8").splitlines()
             if l.upper().startswith("SHOT") and ":" in l]
    obj = meta["objet"].lower()
    lines = [STYLE.format(obj=obj), SCALE.format(obj=obj), ""]
    lines += [f"Shot {i}: {s}" for i, s in enumerate(shots, 1)]
    lines += ["", f"Sound: continuous workshop ASMR, {SOUND.get(meta['mode'], SOUND['repair'])}, "
                  "light upbeat background music.",
              "No human hands, no fingers, no arms or tools entering the frame from outside: every tool is held only by the tiny workers. No full-size people, no giant workers, no text, no logos, no watermark."]
    return "\n".join(lines)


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
