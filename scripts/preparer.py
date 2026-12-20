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


FICHES = ROOT / "data" / "fiches.json"
TEMPS = ["0-2s", "2-5s", "5-8s", "8-10.5s", "10.5-12s", "12-15s"]
LIMITE = 2500  # caractères max d'un prompt Kling

STYLE = ("Photorealistic tilt-shift macro video, vertical 9:16, 15 s in 6 quick-cut shots, slow smooth camera, shallow depth of field, "
         "soft cool light, grey brushed-metal workbench. The real-size {obj} towers over tiny 2 cm workers (coin-on-edge height); "
         "sizes never change.")
EQUIPE = ("CREW: workers aged 20 to 50, men and women, of different origins (light, olive, brown and dark skin), "
          "several skin tones visible in every shot, never a uniform group. "
          "All in ORANGE coveralls with reflective stripes and WHITE hard hats. Every tool is a true-to-life scale model with the "
          "same proportions to the worker as in reality (a drill or hammer about a forearm long, a ladder taller than the worker). "
          "Nobody stands frozen: constant natural movement (walking, bending, gesturing, checking work); idle workers pace or carry things.")
REGLE = ("Follow the shot list literally; add nothing else. Keys, buttons, switches and markings must look exactly like the real "
         "object (real layout, real symbols), never invented.")
NEGATIF = ("NEGATIVE: no human hands or fingers, nothing entering from outside the frame, no full-size people, no giant workers, "
           "no size changes, no invented or gibberish letters, symbols or buttons, no overlay text, no logos, watermark, weapons, "
           "gore, deformed or frozen figurine poses.")


def charger_fiches():
    return load(FICHES)


def build_prompt(fiche, objet):
    """Prompt complet (~2 300 caractères) pour Kling 3.0, 15 s, depuis la fiche de l'objet."""
    obj = objet.lower()
    lines = [STYLE.format(obj=obj), EQUIPE, REGLE, ""]
    for t, plan in zip(TEMPS, fiche["plans"]):
        lines.append(f"[{t}] {plan[0].upper() + plan[1:]}")
    lines += ["", f"SOUND: workshop ASMR, {fiche['son']}; quiet upbeat music, no copyrighted music.", NEGATIF]
    texte = "\n".join(lines)
    if len(texte) > LIMITE:
        print(f"⚠ {objet} : prompt trop long ({len(texte)} caractères, limite {LIMITE}) : raccourcis la fiche.")
    return texte


def refaire(args, cfg, ideas, fiches):
    """--refaire 020="Desk Lamp" : remplace l'objet et le prompt d'un Reel qui n'a pas encore de vidéo."""
    for a in args:
        num, _, objet = a.partition("=")
        folder = REELS / num
        meta = load(folder / "meta.json")
        if meta.get("video_url") or meta.get("video_github"):
            print(f"✘ {num} a déjà une vidéo : on n'y touche pas.")
            continue
        if objet not in fiches:
            print(f"✘ {objet} : pas de fiche dans data/fiches.json.")
            continue
        f = fiches[objet]
        idea = next((i for i in ideas["ideas"] if i["object"] == objet), None)
        if idea is None:
            idea = {"object": objet, "category": f["category"], "mode": f["mode"], "tags": [], "emoji": f["emoji"]}
            ideas["ideas"].append(idea)
        idea.update(mode=f["mode"], emoji=f["emoji"], used=True)
        title, caption, tags = build_caption(idea, ideas["modes"][f["mode"]], cfg, random.Random())
        meta.update(objet=objet, categorie=f["category"], mode=f["mode"], legende=caption, hashtags=tags,
                    couverture_ms=cfg["couverture_ms"])
        for k in ("rate", "erreur"):
            meta.pop(k, None)
        save(folder / "meta.json", meta)
        (folder / "prompt_video.txt").write_text(build_prompt(f, objet) + "\n", encoding="utf-8")
        print(f"↺ {num} -> {title}")
    save(IDEAS, ideas)


IMAGE_STYLE = ("Photorealistic tilt-shift macro photograph, vertical 9:16, 1080x1920, shallow depth of field, soft cool workshop light, "
               "grey brushed-metal workbench with screw holes. The real-size {obj} is shown in close-up and towers over tiny 2 cm workers "
               "(coin-on-edge height) who stand at its base and on it, each with a true-to-life scale tool (same proportions to the "
               "worker as in reality).")
IMAGE_EQUIPE = ("Three to five workers aged 20 to 50, men and women of different origins (light, olive, brown and dark skin), "
                "all in ORANGE coveralls with reflective stripes and WHITE hard hats, caught mid-action in natural poses (walking, "
                "bending, pointing), none frozen like figurines.")
IMAGE_NEGATIF = ("NEGATIVE: no human hands or fingers, no full-size people, no giant workers, no invented or gibberish letters, "
                 "symbols or buttons (real layout only), no overlay text, no logos, no watermark, no deformed figures.")


def build_prompt_image(fiche, objet):
    """Prompt de l'image de départ (Nano Banana) = le plan 1 de la fiche : le dégât en gros plan."""
    plan = fiche["plans"][0]
    return "\n".join([IMAGE_STYLE.format(obj=objet.lower()), IMAGE_EQUIPE, "",
                      "SCENE: " + plan[0].upper() + plan[1:], "", IMAGE_NEGATIF])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nombre", type=int, default=10)
    ap.add_argument("--refaire", nargs="+", metavar="NNN=Objet", default=[],
                    help="réécrit un Reel sans vidéo avec la fiche d'un objet, ex. 020=\"Desk Lamp\"")
    ap.add_argument("--image", metavar="NNN", help="écrit reels/NNN/prompt_image.txt (image de départ Nano Banana, test comparatif)")
    ap.add_argument("--si-moins-de", type=int, default=None,
                    help="ne prépare que s'il reste moins de N Reels pas encore programmés")
    args = ap.parse_args()
    cfg, ideas, fiches = load(CONFIG), load(IDEAS), charger_fiches()
    if args.image:
        meta = load(REELS / args.image / "meta.json")
        (REELS / args.image / "prompt_image.txt").write_text(build_prompt_image(fiches[meta["objet"]], meta["objet"]) + "\n", encoding="utf-8")
        print(f"reels/{args.image}/prompt_image.txt écrit pour {meta['objet']}.")
        return
    if args.refaire:
        refaire(args.refaire, cfg, ideas, fiches)
        return
    if args.si_moins_de is not None:
        planning = load(ROOT / "planning.json") if (ROOT / "planning.json").exists() else {"reels": []}
        done = {r["numero"] for r in planning["reels"] if r["statut"] in ("programme", "publie")}
        left = [p for p in REELS.glob("[0-9][0-9][0-9]*") if p.name not in done] if REELS.exists() else []
        if len(left) >= args.si_moins_de:
            print(f"File suffisante ({len(left)} Reels en attente), rien à préparer.")
            return
    rng = random.Random()
    available = [i for i in ideas["ideas"] if not i.get("used") and i["object"] in fiches]
    if len(available) < args.nombre:
        print(f"Plus assez de fiches ({len(available)} objets prêts) : ajoute des fiches dans data/fiches.json "
              "(un objet sans fiche n'est jamais préparé). Rien préparé.")
        return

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
            # couverture = image de l'objet restauré, vers la fin du Reel (15 s)
            "couverture_ms": cfg["couverture_ms"],
            "cree_le": dt.date.today().isoformat(),
        })
        (folder / "prompt_video.txt").write_text(build_prompt(fiches[idea["object"]], idea["object"]) + "\n", encoding="utf-8")
        print(f"+ reels/{num:03d}  {title}")
    save(IDEAS, ideas)


if __name__ == "__main__":
    main()
