#!/usr/bin/env python3
"""Génère le prochain post à partir de la banque d'idées (data/ideas.json).

Pour chaque post, crée posts/<id>/ avec :
  - cover.jpg      : visuel template (utilisé si aucune vidéo n'est fournie)
  - caption.txt    : légende + hashtags
  - video_prompt.txt : prompt scène par scène pour un générateur vidéo IA
et ajoute une entrée "pending" dans data/posts.json (la base de données).

Usage : python scripts/generate.py [--count N] [--date YYYY-MM-DD]
"""
import argparse
import datetime as dt
import json
import random
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IDEAS = ROOT / "data" / "ideas.json"
POSTS = ROOT / "data" / "posts.json"
CONFIG = ROOT / "config.json"

PALETTES = {  # (fond haut, fond bas, accent)
    "kitchen": ((255, 183, 77), (230, 81, 0), (255, 241, 118)),
    "sport": ((79, 195, 247), (1, 87, 155), (255, 235, 59)),
    "music": ((186, 104, 200), (74, 20, 140), (255, 213, 79)),
    "retro": ((255, 138, 128), (183, 28, 28), (255, 255, 141)),
    "tech": ((77, 208, 225), (0, 77, 64), (255, 214, 0)),
    "garden": ((174, 213, 129), (27, 94, 32), (255, 241, 118)),
    "seasonal": ((239, 83, 80), (27, 94, 32), (255, 255, 255)),
    "home": ((161, 136, 127), (62, 39, 35), (255, 204, 128)),
    "travel": ((128, 222, 234), (0, 96, 100), (255, 224, 130)),
    "toys": ((255, 128, 171), (136, 14, 79), (255, 255, 141)),
    "fashion": ((144, 164, 174), (38, 50, 56), (255, 202, 40)),
}

TITLE_TEMPLATES = [
    "{state} {OBJ}… {HOOK}",
    "10 Tiny Workers vs. One {state_cap} {Obj}!",
    "Can Tiny Workers Fix This {state_cap} {Obj}? 🤔",
    "Tiny Workers Take On A {state_cap} {Obj}! 👷",
]
BUILD_TITLES = [
    "TINY WORKERS BUILD A {OBJ}! 🏗️",
    "100 Tiny Workers Build One Giant {Obj}!",
    "Watch Tiny Workers Build A {Obj} From Scratch! 👷",
]
CTA = [
    "Which object should they fix next? 👇",
    "Comment the next object for the tiny crew! 👇",
    "Follow for daily tiny rescues 🔧",
    "Would you hire this crew? 😄",
]
SCENES = {
    "repair": ["Extreme close-up of the broken {obj}: cracks, loose parts, sparks or dust.",
               "A line of tiny construction workers (hard hats, hi-vis vests) arrives with mini trucks, ladders and cranes.",
               "Step-by-step repair: welding sparks, scaffolding, tiny workers hammering, gluing and tightening screws.",
               "Final reveal: the {obj} fully restored and shiny, workers cheering and waving on top of it."],
    "cleaning": ["Extreme close-up of the filthy {obj}: grime, rust, stains.",
                 "Tiny workers arrive with mini pressure washers, buckets and scrub brushes.",
                 "Satisfying cleaning sequence: foam, scrubbing, pressure-washing stripes revealing the clean surface.",
                 "Final reveal: the {obj} spotless and gleaming, workers posing proudly."],
    "build": ["Empty workbench with raw materials scattered around, blueprint of a {obj} unrolled.",
              "Tiny workers arrive in a convoy with cranes, forklifts and scaffolding.",
              "Time-lapse construction: workers assembling pieces layer by layer, sparks and sawdust.",
              "Final reveal: the finished {obj}, workers celebrating with a tiny ribbon-cutting."],
    "rescue": ["Close-up of the stuck/tangled {obj} in a hopeless situation.",
               "Tiny rescue team arrives with sirens, ropes, mini helicopters and a tow truck.",
               "Coordinated rescue: pulling ropes, untangling, lifting with a mini crane.",
               "Final reveal: the {obj} free and working, rescue team high-fiving."],
    "transformation": ["Close-up of the old, worn-out {obj}, faded and boring.",
                       "Tiny workers arrive with paint cans, sanders and spray guns.",
                       "Makeover sequence: sanding, masking, painting, adding custom details.",
                       "Final reveal: the {obj} transformed into a stunning custom piece, workers admiring it."],
}
STYLE = ("Photorealistic macro shot, shallow depth of field, warm workshop lighting, "
         "tiny realistic miniature workers (about 2 cm tall) at scale with the real object, "
         "vertical 9:16, smooth cinematic camera moves, 15-20 seconds total, satisfying ASMR vibe.")


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def save(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def font(size, bold=True):
    candidates = ["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                  "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
    for c in candidates:
        try:
            return ImageFont.truetype(c, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def wrap(draw, text, fnt, width):
    lines, line = [], ""
    for word in text.split():
        test = f"{line} {word}".strip()
        if draw.textlength(test, font=fnt) <= width:
            line = test
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def strip_emoji(s):
    return re.sub(r"[^\w\s.,!?'…:&-]", "", s).strip()


def render_cover(path, idea, mode_cfg, size, handle):
    w, h = size
    top, bottom, accent = PALETTES.get(idea["category"], PALETTES["home"])
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):  # dégradé vertical
        t = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))

    # bandes de chantier
    stripe_h = 46
    for band_y in (0, h - stripe_h):
        d.rectangle([0, band_y, w, band_y + stripe_h], fill=(255, 202, 40))
        for x in range(-stripe_h, w + stripe_h, 70):
            d.polygon([(x, band_y + stripe_h), (x + 35, band_y + stripe_h),
                       (x + 35 + stripe_h, band_y), (x + stripe_h, band_y)], fill=(33, 33, 33))

    margin = 80
    state = mode_cfg["state"]
    y = 170
    if state:
        f_state = font(92)
        tw = d.textlength(state, font=f_state)
        pad = 28
        d.rounded_rectangle([(w - tw) / 2 - pad, y - 10, (w + tw) / 2 + pad, y + 110],
                            radius=24, fill=(211, 47, 47))
        d.text((w / 2, y + 50), state, font=f_state, fill="white", anchor="mm")
        y += 170

    f_obj = font(130)
    for line in wrap(d, idea["object"].upper(), f_obj, w - 2 * margin):
        d.text((w / 2 + 6, y + 6), line, font=f_obj, fill=(0, 0, 0, 120), anchor="mt")
        d.text((w / 2, y), line, font=f_obj, fill="white", anchor="mt")
        y += 150

    # icône clé / casque stylisé
    cy = y + 200
    d.ellipse([w / 2 - 150, cy - 150, w / 2 + 150, cy + 150], fill=accent)
    d.chord([w / 2 - 105, cy - 95, w / 2 + 105, cy + 115], 180, 360, fill=(255, 202, 40), outline=(33, 33, 33), width=8)
    d.rectangle([w / 2 - 135, cy + 5, w / 2 + 135, cy + 35], fill=(255, 202, 40), outline=(33, 33, 33), width=8)
    d.rectangle([w / 2 - 12, cy - 95, w / 2 + 12, cy + 5], fill=(33, 33, 33))

    f_hook = font(62)
    hook = strip_emoji(mode_cfg["hook"])
    yh = h - 330
    for line in wrap(d, hook, f_hook, w - 2 * margin):
        d.text((w / 2, yh), line, font=f_hook, fill=accent, anchor="mt", stroke_width=4, stroke_fill=(33, 33, 33))
        yh += 78
    d.text((w / 2, h - 95), handle, font=font(40, bold=False), fill="white", anchor="mm")
    img.save(path, "JPEG", quality=92)


def build_caption(idea, mode_cfg, cfg, rng):
    obj = idea["object"]
    state = mode_cfg["state"]
    fmt = dict(OBJ=obj.upper(), Obj=obj, HOOK=mode_cfg["hook"], state=state,
               state_cap=state.capitalize() if state else "")
    templates = BUILD_TITLES if idea["mode"] == "build" else TITLE_TEMPLATES
    title = rng.choice(templates).format(**fmt)
    tags = []
    for t in cfg["core_hashtags"][:2] + idea["tags"] + cfg["core_hashtags"][2:]:
        if t not in tags:
            tags.append(t)
    tags = tags[: cfg["max_hashtags"]]
    caption = f"{title}\n\n{rng.choice(CTA)}\n\n" + " ".join("#" + t for t in tags)
    return title, caption, tags


def build_prompt(idea):
    scenes = SCENES[idea["mode"]]
    lines = [f"SUBJECT: {idea['object']} — mode: {idea['mode']}", f"STYLE: {STYLE}", ""]
    for i, s in enumerate(scenes, 1):
        lines.append(f"SCENE {i}: {s.format(obj=idea['object'].lower())}")
    lines += ["", "NEGATIVE: no text overlays, no logos, no weapons, no gore, no distorted hands."]
    return "\n".join(lines)


def next_slots(cfg, posts, count, start=None):
    """Prochains lundi/mercredi/vendredi libres à l'heure configurée."""
    taken = {p["publish_at"][:10] for p in posts["posts"]}
    day = start or dt.date.today() + dt.timedelta(days=1)
    out = []
    while len(out) < count:
        if day.weekday() in cfg.get("publish_weekdays", [0, 2, 4]) and day.isoformat() not in taken:
            out.append(f"{day.isoformat()}T{cfg['publish_hour']}:00")
        day += dt.timedelta(days=1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=1)
    ap.add_argument("--date", help="première date possible (YYYY-MM-DD)")
    args = ap.parse_args()

    cfg, ideas, posts = load(CONFIG), load(IDEAS), load(POSTS)
    rng = random.Random()
    available = [i for i in ideas["ideas"] if not i.get("used")]
    if len(available) < args.count:
        raise SystemExit(f"Plus assez d'idées ({len(available)} restantes) : complète data/ideas.json")

    start = dt.date.fromisoformat(args.date) if args.date else None
    slots = next_slots(cfg, posts, args.count, start)
    last_cat = posts["posts"][-1]["category"] if posts["posts"] else None

    for slot in slots:
        pool = [i for i in available if i["category"] != last_cat] or available
        idea = rng.choice(pool)
        available.remove(idea)
        idea["used"] = True
        mode_cfg = ideas["modes"][idea["mode"]]
        post_id = f"{slot[:10]}-{slug(idea['object'])}"
        folder = ROOT / "posts" / post_id
        folder.mkdir(parents=True, exist_ok=True)

        title, caption, tags = build_caption(idea, mode_cfg, cfg, rng)
        render_cover(folder / "cover.jpg", idea, mode_cfg, tuple(cfg["cover_size"]), cfg["account_handle"])
        (folder / "caption.txt").write_text(caption + "\n", encoding="utf-8")
        (folder / "video_prompt.txt").write_text(build_prompt(idea) + "\n", encoding="utf-8")

        posts["posts"].append({
            "id": post_id, "object": idea["object"], "category": idea["category"], "mode": idea["mode"],
            "title": title, "hashtags": tags, "publish_at": slot, "timezone": cfg["timezone"],
            "status": "pending", "metricool_id": None,
            "created_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        })
        last_cat = idea["category"]
        print(f"✔ {post_id}  →  {title}")

    save(IDEAS, ideas)
    save(POSTS, posts)


if __name__ == "__main__":
    main()
