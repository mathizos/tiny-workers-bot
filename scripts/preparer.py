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


# 20 s = deux vidéos de 10 s (Kling 3.0 s'arrête à 15 s) : partie A (plans 1-4) puis partie B (plans 5-8).
SCENE_BEATS = {
    "repair": ["Wide establishing shot: the broken {obj} lies on a grey metal workbench, damage clearly visible (cracks, chips, loose parts). A crowd of tiny workers walks in and surrounds it, pointing up at the damage.",
               "Tiny workers set up a jobsite around it: yellow mini crane, scaffolding against the {obj}, portable work lights on tripods, cable reels.",
               "Close-up: workers on the scaffolding inspect the crack with flashlights, a foreman checks a blueprint.",
               "Demolition close-up: angle grinders throwing sparks, workers clearing broken fragments with wheelbarrows.",
               "Same jobsite, work continues: the mini crane lifts a matching replacement part into place with chains.",
               "Close-up: workers fill and weld the seams, sparks and fine dust in the light.",
               "Finishing: workers sand and polish the repaired area with orbital sanders until it matches the original finish.",
               "Final reveal: the {obj} fully restored and pristine, workers standing proudly at its base, camera slowly pulling back."],
    "cleaning": ["Wide establishing shot: the filthy {obj} on a grey metal workbench, covered in grime and stains. Tiny workers walk in and look up at it.",
                 "Workers set up: mini pressure washers, buckets, foam cannons, hoses unrolled, work lights on tripods.",
                 "Workers climb ladders against the {obj} and start scraping off thick crusted dirt.",
                 "Close-up: foam cannons cover the {obj} in thick white foam.",
                 "Same jobsite, work continues: pressure-washer stripes reveal clean shiny surface through the grime.",
                 "Close-up: workers scrub the details with brushes, rinsing with hoses.",
                 "Detail work: workers polish with tiny cloths and dry the surface with blowers.",
                 "Final reveal: the {obj} spotless and gleaming, workers lined up proudly at its base, camera slowly pulling back."],
    "build": ["Wide establishing shot: raw materials piled on a grey metal workbench, tiny workers unroll a blueprint of a {obj}.",
              "Jobsite setup: yellow mini crane, forklifts carrying materials, scaffolding, work lights on tripods.",
              "Close-up: workers lay the base, measuring and cutting pieces with mini saws.",
              "The structure rises: the crane lifts big pieces into place, workers guide them with ropes.",
              "Same jobsite, work continues: welding sparks, workers bolting the upper sections from the scaffolding.",
              "Close-up: workers add the details piece by piece.",
              "Finishing: workers paint and decorate, scaffolding comes down.",
              "Final reveal: the finished {obj}, workers celebrating at its base, camera slowly pulling back."],
    "rescue": ["Wide establishing shot: the stuck, tangled {obj} on a grey metal workbench in a hopeless situation. Tiny workers rush in with flashing lights.",
               "Rescue setup: mini crane, tow truck, ropes, flashing amber lights, work lights on tripods.",
               "Close-up: a foreman with a radio directs teams, workers attach ropes and hooks to the {obj}.",
               "Teams pull ropes together in rhythm, the crane strains.",
               "Same rescue scene continues: the {obj} starts to come free, workers cheer and keep pulling.",
               "Close-up: workers untangle and cut the last knots, clean off the debris.",
               "Workers check the {obj} carefully and fix the last small damage.",
               "Final reveal: the {obj} free and working, workers cheering at its base, camera slowly pulling back."],
    "transformation": ["Wide establishing shot: the old, faded {obj} on a grey metal workbench. Tiny workers walk in and look up at it.",
                       "Setup: sanders, spray guns, paint cans, masking tape rolls, work lights on tripods.",
                       "Close-up: workers sand off the old finish, clouds of fine dust.",
                       "Workers mask areas with tape and prime the surface.",
                       "Same jobsite, work continues: workers spray bold new colours with spray guns.",
                       "Close-up: workers paint custom details with tiny brushes.",
                       "Workers remove the masking tape and polish the new finish.",
                       "Final reveal: the {obj} transformed into a stunning custom piece, workers admiring it from its base, camera slowly pulling back."],
}
SCALE = ("SCALE RULES (strict, every shot): each worker is a 2 cm miniature, about the height of a coin standing on edge. "
         "The {obj} is its real everyday size, so it towers over the workers. Workers, tools and vehicles stay the same tiny "
         "size in every shot; the {obj} never changes size.")
STYLE = ("Photorealistic tilt-shift macro, shallow depth of field, soft cool workshop light. "
         "Dozens of tiny realistic miniature workers wearing ORANGE coveralls with reflective stripes "
         "and WHITE hard hats, on a grey brushed-metal workbench with screw holes. "
         "Vertical 9:16, 1080x1920, quick cuts between shots, smooth slow camera moves.")
AUDIO = "AUDIO: continuous workshop ASMR — grinders, drills, hammer taps, sanding, light upbeat background track, medium volume (~-20 dB). Original sound, no copyrighted music."
NEGATIVE = ("NEGATIVE: no human hands, no fingers, no full-size people, no giant workers, no object shrinking or growing, "
            "no text overlays, no logos, no watermark, no weapons, no gore, no deformed figures.")


def build_prompt(idea):
    obj = idea["object"].lower()
    lines = [f"SUBJECT: {idea['object']} — mode: {idea['mode']}", f"STYLE: {STYLE}", SCALE.format(obj=obj)]
    for i, s in enumerate(SCENE_BEATS[idea["mode"]], 1):
        if i in (1, 5):
            lines += ["", "PART A (0-10 s):" if i == 1 else "PART B (10-20 s):"]
        lines.append(f"SHOT {i}: {s.format(obj=obj)}")
    lines += ["", AUDIO, NEGATIVE]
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
            # couverture = image de l'objet restauré, vers la fin du Reel (20 s)
            "couverture_ms": cfg["couverture_ms"],
            "cree_le": dt.date.today().isoformat(),
        })
        (folder / "prompt_video.txt").write_text(build_prompt(idea) + "\n", encoding="utf-8")
        print(f"+ reels/{num:03d}  {title}")
    save(IDEAS, ideas)


if __name__ == "__main__":
    main()
