#!/usr/bin/env python3
"""Remplit la file de Reels : crée reels/NNN/ pour les prochaines idées de data/ideas.json.

Chaque dossier contient :
  meta.json         légende, hashtags, objet, instant de la couverture (couverture_ms), ordre
  prompt_video.txt  le prompt plan par plan à donner au générateur vidéo IA
Il reste à y déposer video.mp4 (1080x1920, 9:16) : le Reel passe alors "en_file"
et publier.py le programme sur Buffer.

Usage : python scripts/preparer.py --nombre 10
"""
import argparse
import datetime as dt
import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IDEAS = ROOT / "data" / "ideas.json"
CONFIG = ROOT / "config.json"
REELS = ROOT / "reels"


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def save(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build_caption(idea, mode_cfg, cfg, rng):
    """Format calqué sur le Reel de référence :
    ✏️ BROKEN PENCIL… TINY WORKERS TO THE RESCUE! 🔧
    #TinyWorkers #BrokenPencil #PencilRepair #MiniatureRepair #AIminiWorld"""
    obj, state = idea["object"], mode_cfg["state"]
    camel = re.sub(r"[^A-Za-z0-9]", "", obj.title())
    title = f"{idea.get('emoji', '🔧')} {state + ' ' if state else ''}{obj.upper()}… {mode_cfg['hook']}"
    tags = []
    for t in (cfg["core_hashtags"] + [f"{state.capitalize()}{camel}" if state else camel,
              f"{camel}{mode_cfg['tag_verb']}"] + cfg.get("tail_hashtags", [])):
        if t not in tags:
            tags.append(t)
    return title, title + "\n" + " ".join("#" + t for t in tags), tags


SCENE_BEATS = {
    "repair": ["Wide establishing shot: the broken {obj} lies on a grey metal workbench, damage clearly visible (cracks, splinters, loose parts). A crowd of tiny workers walks in and surrounds it, pointing at the damage.",
               "Tiny workers set up a jobsite around it: yellow mini crane lifting a part with chains, portable work lights on tripods, cable reels, a small equipment cart.",
               "Repair in progress, close-up: angle grinders throwing sparks, power drills, workers clearing debris, filling the damaged area with matching material.",
               "Finishing: workers sanding the repaired area with orbital sanders, fine dust in the light, painting/polishing to match the original finish.",
               "Reassembly: a team fits the last component back in place with wrenches and hammers.",
               "Final reveal: the {obj} fully restored and pristine, workers standing proudly around it with their equipment, camera slowly pushing in."],
    "cleaning": ["Wide establishing shot: the filthy {obj} on a grey metal workbench, covered in grime, rust and stains. Tiny workers walk in and inspect it.",
                 "Workers set up: mini pressure washers, buckets, foam cannons, work lights on tripods, hoses unrolled.",
                 "Satisfying cleaning close-ups: foam spraying, pressure-washer stripes revealing clean surface, workers scrubbing with brushes.",
                 "Detail work: workers polishing with tiny cloths, rinsing, drying with blowers.",
                 "Final reveal: the {obj} spotless and gleaming, workers lined up proudly, camera slowly pushing in."],
    "build": ["Wide establishing shot: raw materials scattered on a grey metal workbench, tiny workers unroll a blueprint of a {obj}.",
              "Jobsite setup: yellow mini crane, forklifts, scaffolding, work lights on tripods.",
              "Construction close-ups: welding sparks, saws, workers assembling pieces layer by layer.",
              "Finishing: workers painting and tightening the final bolts.",
              "Final reveal: the finished {obj}, workers celebrating around it, camera slowly pushing in."],
    "rescue": ["Wide establishing shot: the stuck/tangled {obj} on a grey metal workbench in a hopeless situation. Tiny workers rush in.",
               "Rescue setup: mini crane, tow truck, ropes, flashing lights, work lights on tripods.",
               "Coordinated rescue close-ups: teams pulling ropes, crane lifting, untangling.",
               "Final reveal: the {obj} free and working, workers cheering, camera slowly pushing in."],
    "transformation": ["Wide establishing shot: the old, faded {obj} on a grey metal workbench. Tiny workers walk in and inspect it.",
                       "Setup: sanders, spray guns, paint cans, masking tape rolls, work lights on tripods.",
                       "Makeover close-ups: sanding off old finish, masking, spray painting, adding custom details.",
                       "Final reveal: the {obj} transformed into a stunning custom piece, workers admiring it, camera slowly pushing in."],
}
STYLE = ("Photorealistic tilt-shift macro, shallow depth of field, soft cool workshop light. "
         "Dozens of tiny realistic miniature figurines (about 2 cm tall) wearing ORANGE coveralls with reflective stripes "
         "and WHITE hard hats, at true scale next to the real-size object, on a grey brushed-metal workbench with screw holes. "
         "Vertical 9:16 (720x1280 or 1080x1920), 24 fps, 10 seconds, quick cuts between shots (~1.5 s each), smooth slow camera moves.")
AUDIO = "AUDIO: continuous workshop ASMR — grinders, drills, hammer taps, sanding, light upbeat background track, medium volume (~-20 dB). Original sound, no copyrighted music."


def build_prompt(idea):
    lines = [f"SUBJECT: {idea['object']} — mode: {idea['mode']}", f"STYLE: {STYLE}", ""]
    for i, s in enumerate(SCENE_BEATS[idea["mode"]], 1):
        lines.append(f"SHOT {i}: {s.format(obj=idea['object'].lower())}")
    lines += ["", AUDIO, "NEGATIVE: no human hands or full-size people in frame, no text overlays, no logos, no watermark, no weapons, no gore, no deformed figures, object must keep realistic proportions."]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nombre", type=int, default=10)
    ap.add_argument("--si-moins-de", type=int, default=None,
                    help="ne prépare que s'il reste moins de N Reels pas encore programmés")
    args = ap.parse_args()
    cfg, ideas = load(CONFIG), load(IDEAS)
    if args.si_moins_de is not None:
        planning = load(ROOT / "planning.json") if (ROOT / "planning.json").exists() else {"reels": []}
        done = {r["numero"] for r in planning["reels"] if r["statut"] in ("programme", "publie")}
        left = [p for p in REELS.glob("[0-9][0-9][0-9]*") if p.name not in done] if REELS.exists() else []
        if len(left) >= args.si_moins_de:
            print(f"File suffisante ({len(left)} Reels en attente), rien à préparer.")
            return
    rng = random.Random()
    available = [i for i in ideas["ideas"] if not i.get("used")]
    if len(available) < args.nombre:
        raise SystemExit(f"Plus assez d'idées ({len(available)}) : complète data/ideas.json")

    REELS.mkdir(exist_ok=True)
    existing = sorted(int(p.name[:3]) for p in REELS.glob("[0-9][0-9][0-9]*"))
    num = existing[-1] if existing else 0
    last_cat = None
    for _ in range(args.nombre):
        pool = [i for i in available if i["category"] != last_cat] or available
        idea = rng.choice(pool)
        available.remove(idea)
        idea["used"] = True
        last_cat = idea["category"]
        num += 1
        folder = REELS / f"{num:03d}"
        folder.mkdir()
        mode_cfg = ideas["modes"][idea["mode"]]
        title, caption, tags = build_caption(idea, mode_cfg, cfg, rng)
        save(folder / "meta.json", {
            "numero": f"{num:03d}", "ordre": num, "objet": idea["object"], "categorie": idea["category"],
            "mode": idea["mode"], "legende": caption, "hashtags": tags,
            # couverture = image de l'objet restauré, vers la fin d'un Reel de 10 s
            "couverture_ms": cfg["couverture_ms"],
            "cree_le": dt.date.today().isoformat(),
        })
        (folder / "prompt_video.txt").write_text(build_prompt(idea) + "\n", encoding="utf-8")
        print(f"+ reels/{num:03d}  {title}")
    save(IDEAS, ideas)


if __name__ == "__main__":
    main()
