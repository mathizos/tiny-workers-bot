#!/usr/bin/env python3
"""Range chaque vidéo de Reel dans la Release GitHub « videos » (reel-NNN.mp4).

Source : reels/NNN/video.mp4 (générée ou déposée), le lien video_url de meta.json, ou les deux
morceaux video_url_a + video_url_b (2 × 10 s), collés ici avec ffmpeg en un Reel de 20 s.
Une fois rangée, meta.json reçoit "video_github" : publier.py s'en sert ensuite
(copie permanente, même si le lien d'origine expire).

Les vidéos ne sont pas dans les fichiers du dépôt (trop lourdes) mais dans la Release.
Nécessite la commande gh et GH_TOKEN (fournis par GitHub Actions).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REELS = ROOT / "reels"
TAG = "videos"


def gh(*args, check=True):
    return subprocess.run(["gh", *args], check=check, capture_output=True, text=True)


def ensure_release():
    if gh("release", "view", TAG, check=False).returncode != 0:
        gh("release", "create", TAG, "--title", "Vidéos des Reels",
           "--notes", "Une vidéo par Reel (reel-NNN.mp4), rangée automatiquement.")


def fetch(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": "tiny-workers-bot"})
    with urllib.request.urlopen(req, timeout=600) as r, open(dest, "wb") as f:
        f.write(r.read())
    if dest.stat().st_size < 100_000:
        dest.unlink()
        raise ValueError("le lien ne renvoie pas une vidéo (fichier trop petit)")


def has_audio(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                        "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return bool(r.stdout.strip())


def join(parts, dest):
    """Colle les morceaux bout à bout en 1080x1920 / 30 i/s (réencodage : formats parfois différents)."""
    args, chains, labels = [], [], ""
    for p in parts:
        args += ["-i", str(p)]
    for i, p in enumerate(parts):
        chains.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=decrease,"
                      f"pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p[v{i}]")
        if has_audio(p):
            chains.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]")
        else:  # morceau muet : silence de la même durée
            chains.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{duration(p)}[a{i}]")
        labels += f"[v{i}][a{i}]"
    chains.append(f"{labels}concat=n={len(parts)}:v=1:a=1[v][a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args, "-filter_complex", ";".join(chains),
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(dest)],
                   check=True, capture_output=True, text=True)


def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                       capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def main():
    repo = os.environ.get("GITHUB_REPOSITORY", "mathizos/tiny-workers-bot")
    errors, done = [], 0
    for d in sorted(p for p in REELS.glob("[0-9][0-9][0-9]*") if (p / "meta.json").exists()):
        meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
        if meta.get("video_github"):
            continue
        video = d / "video.mp4"
        try:
            if not video.exists():
                if meta.get("video_url_a") or meta.get("video_url_b"):
                    if not (meta.get("video_url_a") and meta.get("video_url_b")):
                        print(f"{d.name} : en attente de la partie {'B' if meta.get('video_url_a') else 'A'}.")
                        continue
                    print(f"{d.name} : téléchargement des parties A et B, collage en un Reel…")
                    with tempfile.TemporaryDirectory() as tmp:
                        pa, pb = Path(tmp) / "a.mp4", Path(tmp) / "b.mp4"
                        fetch(meta["video_url_a"], pa)
                        fetch(meta["video_url_b"], pb)
                        join([pa, pb], video)
                    print(f"  durée {duration(video):.1f} s, {video.stat().st_size // 1_000_000} Mo")
                elif meta.get("video_url"):
                    print(f"{d.name} : téléchargement depuis le lien…")
                    fetch(meta["video_url"], video)
                else:
                    continue
            if done == 0:
                ensure_release()
            name = f"reel-{d.name}.mp4"
            # gh garde le nom du fichier envoyé : copie temporaire au bon nom (le "#..." n'est qu'une étiquette)
            with tempfile.TemporaryDirectory() as tmp:
                named = Path(tmp) / name
                shutil.copyfile(video, named)
                gh("release", "upload", TAG, str(named), "--clobber")
            meta["video_github"] = f"https://github.com/{repo}/releases/download/{TAG}/{name}"
            (d / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            done += 1
            print(f"✔ {d.name} rangée dans GitHub : {meta['video_github']}")
        except (urllib.error.URLError, ValueError, subprocess.CalledProcessError) as e:
            detail = getattr(e, "stderr", "") or str(e)
            errors.append(f"{d.name} : vidéo non rangée — {detail.strip()[:300]}")
            print(f"✘ {errors[-1]}", file=sys.stderr)
    print(f"Vidéos rangées dans GitHub : {done}.")
    if errors:
        with open(os.getenv("RAPPORT_ERREURS", "/dev/null"), "a", encoding="utf-8") as f:
            f.write("\n".join(errors) + "\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
