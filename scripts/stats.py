#!/usr/bin/env python3
"""Statistiques des vidéos publiées (Instagram + TikTok) via Buffer -> STATS.md et data/stats.json."""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from publier import PLANNING, REELS, ROOT, BufferError, gql, load_json  # noqa: E402

Q = """query($id: PostId!) { post(input: {id: $id}) { id status sentAt externalLink
    metrics { type value unit } metricsUpdatedAt } }"""
COLS = ["views", "reach", "reactions", "comments", "shares", "saves", "averageTimeWatched", "engagementRate"]


def main():
    token = os.getenv("BUFFER_TOKEN") or os.getenv("BUFFER_API_KEY")
    planning = load_json(PLANNING, {"reels": []})
    rows = []
    for r in planning["reels"]:
        meta = load_json(REELS / r["numero"] / "meta.json", {})
        for plat, bid, st in (("instagram", r.get("buffer_id"), r["statut"]),
                              ("tiktok", (r.get("tiktok") or {}).get("buffer_id"), (r.get("tiktok") or {}).get("statut"))):
            if not bid or st != "publie":
                continue
            try:
                p = gql(token, Q, {"id": bid})["post"]
            except BufferError as e:
                print(f"{plat} {r['numero']} : {e}")
                continue
            m = {x["type"]: x["value"] for x in (p.get("metrics") or [])}
            rows.append({"numero": r["numero"], "objet": meta.get("objet"), "mode": meta.get("mode"),
                         "duree": "15 s" if r["numero"] >= "011" else "10 s", "plateforme": plat,
                         "publie_le": (p.get("sentAt") or "")[:10], "lien": p.get("externalLink"),
                         "maj": p.get("metricsUpdatedAt"), "metrics": m})
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "stats.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    out = ["# Statistiques (Buffer, mises à jour 1 fois par jour)\n"]
    for plat in ("instagram", "tiktok"):
        out.append(f"\n## {plat.capitalize()}\n\n| Reel | Objet | Mode | Durée | Publié | " + " | ".join(COLS) + " |")
        out.append("|" + "---|" * (5 + len(COLS)))
        for x in sorted((x for x in rows if x["plateforme"] == plat), key=lambda x: -x["metrics"].get("views", 0)):
            out.append(f"| {x['numero']} | {x['objet']} | {x['mode']} | {x['duree']} | {x['publie_le']} | "
                       + " | ".join(f"{x['metrics'].get(c, '')}" for c in COLS) + " |")
    (ROOT / "STATS.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
