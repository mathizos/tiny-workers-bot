#!/usr/bin/env python3
"""Écrit A_GENERER.md : les prochains Reels qui attendent une vidéo, avec les prompts prêts
à coller dans Higgsfield. C'est le seul fichier que Muse a besoin de lire.

Un Reel dure 20 s = deux vidéos de 10 s (Kling 3.0 s'arrête à 15 s) : partie A puis partie B.
GitHub les colle ensemble automatiquement (archiver.py)."""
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
SUITE = "Continuation of the same scene: same {obj}, same workers, same jobsite, same workbench and lighting."
SOUND = {"cleaning": "pressure-washer spray, scrubbing, water", "build": "hammering, drilling, welding sparks",
         "rescue": "sirens, winches, ropes creaking", "transformation": "sanding, spray painting, polishing",
         "repair": "grinders, drills, hammer taps, sanding"}


def parts(folder, meta):
    shots = [l.split(":", 1)[1].strip() for l in (folder / "prompt_video.txt").read_text(encoding="utf-8").splitlines()
             if l.upper().startswith("SHOT") and ":" in l]
    obj = meta["objet"].lower()
    half = (len(shots) + 1) // 2
    out = []
    for p, chunk in (("A", shots[:half]), ("B", shots[half:])):
        lines = ([SUITE.format(obj=obj)] if p == "B" else []) + [STYLE.format(obj=obj), SCALE.format(obj=obj), ""]
        lines += [f"Shot {i}: {s}" for i, s in enumerate(chunk, 1)]
        lines += ["", f"Sound: continuous workshop ASMR, {SOUND.get(meta['mode'], SOUND['repair'])}, "
                      "light upbeat background music.",
                  "No human hands, no fingers, no full-size people, no giant workers, no text, no logos, no watermark."]
        out.append((p, "\n".join(lines)))
    return out


def main():
    planning = json.loads((ROOT / "planning.json").read_text(encoding="utf-8"))
    statut = {r["numero"]: r["statut"] for r in planning["reels"]}
    todo = []
    for d in sorted(p for p in REELS.glob("[0-9][0-9][0-9]*") if (p / "meta.json").exists()):
        meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
        if (meta.get("video_url") or meta.get("video_github") or (meta.get("video_url_a") and meta.get("video_url_b"))
                or statut.get(d.name) in ("ecarte", "publie", "programme")):
            continue
        todo.append((d, meta))
    out = ["# Vidéos à générer", "",
           "Fichier mis à jour automatiquement. **Chaque Reel = 2 vidéos (partie A puis partie B)**, "
           "réglages Higgsfield pour chacune : **Kling 3.0 · 9:16 · 10 s · 1080p · son activé**. "
           "GitHub les colle ensemble en un Reel de 20 s.", "",
           "Une fois générées : ajouter deux lignes `NNNA lien.mp4` et `NNNB lien.mp4` à la fin de "
           "[liens_videos.txt](liens_videos.txt), puis *Commit changes*.", ""]
    if not todo:
        out.append("✅ Rien à générer pour l'instant.")
    for d, meta in todo[:COMBIEN]:
        out += [f"## {d.name} — {meta['objet']} ({meta['mode']})", ""]
        for p, text in parts(d, meta):
            recue = " ✅ déjà reçue" if meta.get(f"video_url_{p.lower()}") else ""
            out += [f"### {d.name}{p} — partie {p} ({'0-10 s' if p == 'A' else '10-20 s'}){recue}", "", "```", text, "```", ""]
    (ROOT / "A_GENERER.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"A_GENERER.md : {min(len(todo), COMBIEN)} Reel(s) à générer (sur {len(todo)} en attente).")


if __name__ == "__main__":
    main()
