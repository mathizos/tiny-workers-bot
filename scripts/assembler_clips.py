#!/usr/bin/env python3
"""Assemble 6 clips de 3 s en une vidéo verticale de ~15 s (accélérée, son conservé).

Usage : python3 scripts/assembler_clips.py sortie.mp4 clip1.mp4 clip2.mp4 ... clip6.mp4 [--vitesse 1.25]
Les clips sont mis bout à bout, coupes franches. Vidéo et son sont accélérés ensemble.
"""
import argparse
import subprocess
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sortie")
    ap.add_argument("clips", nargs="+")
    ap.add_argument("--vitesse", type=float, default=1.25)
    a = ap.parse_args()
    n, v = len(a.clips), a.vitesse
    cmd = ["ffmpeg", "-v", "error", "-y"]
    for c in a.clips:
        cmd += ["-i", c]
    parts = []
    for i in range(n):
        parts.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
                     f"setsar=1,fps=30,setpts=PTS/{v}[v{i}]")
        parts.append(f"[{i}:a]aresample=44100,atempo={v}[a{i}]")
    ins = "".join(f"[v{i}][a{i}]" for i in range(n))
    parts.append(f"{ins}concat=n={n}:v=1:a=1[v][a]")
    cmd += ["-filter_complex", ";".join(parts), "-map", "[v]", "-map", "[a]",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "aac", a.sortie]
    sys.exit(subprocess.call(cmd))


if __name__ == "__main__":
    main()
