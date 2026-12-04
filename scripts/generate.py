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
from zoneinfo import ZoneInfo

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
    lines += ["", AUDIO, "NEGATIVE: no text overlays, no logos, no watermark, no weapons, no gore, no deformed figures, object must keep realistic proportions."]
    return "\n".join(lines)


def next_slots(cfg, posts, count, start=None):
    """Prochains créneaux libres (jours et heures de config.json)."""
    taken = {p["publish_at"] for p in posts["posts"]}
    now = local_now(cfg)
    day = start or now.date()
    out = []
    while len(out) < count:
        if day.weekday() in cfg["publish_weekdays"]:
            for hm in cfg["publish_times"]:
                slot = f"{day.isoformat()}T{hm}:00"
                if slot not in taken and dt.datetime.fromisoformat(slot) > now + dt.timedelta(hours=1) \
                        and len(out) < count:
                    out.append(slot)
        day += dt.timedelta(days=1)
    return out


def local_now(cfg):
    return dt.datetime.now(ZoneInfo(cfg["timezone"])).replace(tzinfo=None, microsecond=0)


def upcoming(cfg, posts):
    now = local_now(cfg).isoformat()
    return [p for p in posts["posts"] if p["publish_at"] > now and p["status"] in ("pending", "scheduled")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=1)
    ap.add_argument("--fill", type=int, metavar="N",
                    help="génère juste ce qu'il faut pour avoir N posts à venir dans la base")
    ap.add_argument("--date", help="première date possible (YYYY-MM-DD)")
    args = ap.parse_args()

    cfg, ideas, posts = load(CONFIG), load(IDEAS), load(POSTS)
    rng = random.Random()
    if args.fill is not None:
        args.count = max(0, args.fill - len(upcoming(cfg, posts)))
        if args.count == 0:
            print("Base déjà remplie, rien à générer.")
            return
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
