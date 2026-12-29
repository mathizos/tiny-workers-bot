#!/usr/bin/env python3
"""Lit liens_videos.txt, le seul fichier que Muse modifie, et écrit RAPPORT_MUSE.md (lu par Claude).

Lignes comprises (une par ligne, ajoutées à la fin du fichier) :
  011 https://…mp4        lien de la vidéo du Reel 011  -> reels/011/meta.json (video_url)
  011A / 011B https://…   vidéo en deux morceaux (collés par archiver.py)
  012 RATE raison         Reel raté deux fois           -> meta "rate" : le Reel est écarté
  CREDITS 850             solde Higgsfield après la session
  PRIX 38                 crédits pour une vidéo de 15 s en 1080p
  NOTE texte libre        message pour Claude
  LOGO https://…png       proposition de photo de profil
  TEST TEXTE https://…    vidéo du test comparatif faite avec le prompt texte seul   (n'affecte aucun Reel)
  TEST PHOTO https://…    image de départ (Nano Banana) du test comparatif
  TEST IMAGE https://…    vidéo du test comparatif animée depuis l'image de départ
Tout est idempotent : on peut relancer sans effet de bord."""
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINE = re.compile(r"^\s*(\d{1,3})([ABab]?)\s+(https://\S+)\s*$")
RATE = re.compile(r"^\s*(\d{1,3})\s+RAT[EÉ]\b\s*(.*)$", re.I)
KV = re.compile(r"^\s*(CREDITS|CRÉDITS|PRIX)\s+(\d+)\b\s*(.*)$", re.I)
NOTE = re.compile(r"^\s*NOTE\s*:?\s*(.+)$", re.I)
TEST = re.compile(r"^\s*TEST\s+(TEXTE|PHOTO|IMAGE|REF|DEFAUT|REPARE|FIN|PLAN1|PLAN6|CLIP[1-6]|VERSIONC)(?:\s+[^\s/]+)?\s+(https://\S+)\s*(.*)$", re.I)
LOGO = re.compile(r"^\s*LOGO\s*(\d*)\s+(https://\S+)\s*(.*)$", re.I)
SEUIL_CREDITS = 200


def load_meta(num):
    p = ROOT / "reels" / num / "meta.json"
    return p, (json.loads(p.read_text(encoding="utf-8")) if p.exists() else None)


def save(p, meta):
    p.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    path = ROOT / "liens_videos.txt"
    if not path.exists():
        return
    added, errors, notes, rates, logos, tests = 0, [], [], [], [], []
    credits = prix = None
    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if m := KV.match(raw):
            if m.group(1).upper() == "PRIX":
                prix = (int(m.group(2)), n)
            else:
                credits = (int(m.group(2)), n)
            continue
        if m := TEST.match(raw):
            tests.append((n, m.group(1).upper(), m.group(2), m.group(3).strip()))
            continue
        if m := LOGO.match(raw):
            logos.append((n, m.group(2), m.group(3).strip()))
            continue
        if m := NOTE.match(raw):
            notes.append((n, m.group(1).strip()))
            continue
        if m := RATE.match(raw):
            num, why = m.group(1).zfill(3), (m.group(2).strip() or "raté")
            p, meta = load_meta(num)
            if meta is None:
                errors.append(f"ligne {n} : le Reel {num} n'existe pas")
                continue
            rates.append((n, num, meta.get("objet", "?"), why))
            if not meta.get("video_github") and meta.get("rate") != why:
                meta["rate"] = why
                save(p, meta)
                print(f"- Reel {num} écarté : {why}")
            continue
        m = LINE.match(raw)
        if not m:
            errors.append(f"ligne {n} illisible : « {raw.strip()[:80]} » (format attendu : 011 https://…mp4)")
            continue
        num, part, url = m.group(1).zfill(3), m.group(2).lower(), m.group(3)
        key = f"video_url_{part}" if part else "video_url"
        p, meta = load_meta(num)
        if meta is None:
            errors.append(f"ligne {n} : le Reel {num} n'existe pas")
            continue
        if meta.get(key) == url or meta.get("video_github"):
            continue
        meta[key] = url
        meta.pop("rate", None)  # une vidéo arrivée après coup annule l'échec
        save(p, meta)
        added += 1
        print(f"+ Reel {num}{part.upper()} : lien enregistré")
    print(f"Liens importés : {added}.")

    out = ["# Rapport de Muse (pour Claude)", "",
           "Fichier mis à jour automatiquement à partir des lignes `CREDITS`, `PRIX`, `RATE` et `NOTE` "
           "de liens_videos.txt. Claude y répond dans CONSIGNES_MUSE.md.", ""]
    if credits:
        alerte = " ⚠️ **moins de 200 : prévenir Mathis**" if credits[0] < SEUIL_CREDITS else ""
        out.append(f"- **Crédits restants** : {credits[0]} (ligne {credits[1]}){alerte}")
    if prix:
        out.append(f"- **Prix d'une vidéo** : {prix[0]} crédits (ligne {prix[1]})")
    out += ["", "## Reels ratés", ""] + ([f"- ligne {n} : **{num}** {obj} — {why}" for n, num, obj, why in rates] or ["(aucun)"])
    out += ["", "## Notes de Muse", ""] + ([f"- ligne {n} : {t}" for n, t in notes] or ["(aucune)"])
    if tests:
        noms = {"TEXTE": "vidéo prompt texte seul", "PHOTO": "image de départ (Nano Banana)", "IMAGE": "vidéo animée depuis l'image",
                "REF": "image de référence de l'équipe", "DEFAUT": "image de départ plan 1 (défaut visible)", "REPARE": "image lampe réparée éteinte", "FIN": "image lampe allumée", "PLAN1": "clip plan 1 (3 s)", "PLAN6": "clip plan 6 (3 s)"}
        noms.update({"VERSIONC": "version C ukulélé (image ChatGPT + vidéo 15 s)"}); noms.update({f"CLIP{i}": f"clip plan {i} (3 s)" for i in range(1, 7)})
        out += ["", "## Tests (comparatif et plan par plan)", ""]
        out += [f"- ligne {n} : {noms[k]} — [lien]({u})" + (f" — {c}" if c else "") for n, k, u, c in tests]
    if logos:
        out += ["", "## Propositions de logo (à choisir par Mathis)", ""]
        out += [f"- ligne {n} : [image]({u})" + (f" — {c}" if c else "") for n, u, c in logos]
    if errors:
        out += ["", "## Lignes à corriger", ""] + [f"- {e}" for e in errors]
    (ROOT / "RAPPORT_MUSE.md").write_text("\n".join(out) + "\n", encoding="utf-8")

    if errors:
        with open(os.getenv("RAPPORT_ERREURS", "/dev/null"), "a", encoding="utf-8") as f:
            f.write("liens_videos.txt :\n" + "\n".join(errors) + "\n")
        print("\n".join(errors), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
