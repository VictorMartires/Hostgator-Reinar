#!/usr/bin/env python3
"""Convert PNG assets to responsive WebP variants using ffmpeg.

The script is intentionally non-destructive: PNG files are never changed.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--sizes", type=int, nargs="+", default=[480, 720, 900])
    parser.add_argument("--quality", type=int, default=78)
    parser.add_argument("--glob", default="**/*.png", help="Recursive glob relative to input-dir")
    parser.add_argument("--overwrite", action="store_true")
    parser.add_argument("--upscale", action="store_true", help="Allow output wider than source")
    return parser.parse_args()


def run() -> int:
    args = parse_args()
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        print("Erro: ffmpeg não está instalado ou não está no PATH.", file=sys.stderr)
        return 2
    if not args.input_dir.is_dir():
        print(f"Erro: diretório de entrada inexistente: {args.input_dir}", file=sys.stderr)
        return 2
    if not 1 <= args.quality <= 100:
        print("Erro: --quality deve estar entre 1 e 100.", file=sys.stderr)
        return 2
    sizes = sorted(set(args.sizes))
    if any(size <= 0 for size in sizes):
        print("Erro: todos os tamanhos devem ser positivos.", file=sys.stderr)
        return 2

    converted = skipped = 0
    for source in sorted(args.input_dir.glob(args.glob)):
        if not source.is_file():
            continue
        relative = source.relative_to(args.input_dir)
        stem = relative.with_suffix("")
        probe = subprocess.run(
            [ffmpeg, "-v", "error", "-i", str(source), "-f", "null", "-"],
            capture_output=True,
            text=True,
        )
        if probe.returncode != 0:
            print(f"Ignorado (imagem inválida): {source}", file=sys.stderr)
            continue
        for width in sizes:
            target = args.output_dir / stem.parent / f"{stem.name}-{width}.webp"
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists() and not args.overwrite:
                skipped += 1
                continue
            scale = f"scale={width}:-2"
            if not args.upscale:
                scale += ":force_original_aspect_ratio=decrease"
            command = [
                ffmpeg,
                "-y",
                "-loglevel",
                "error",
                "-i",
                str(source),
                "-vf",
                scale,
                "-c:v",
                "libwebp",
                "-q:v",
                str(args.quality),
                str(target),
            ]
            result = subprocess.run(command)
            if result.returncode != 0:
                print(f"Falha ao converter: {source} → {target}", file=sys.stderr)
                return result.returncode
            converted += 1
            print(f"OK {source} → {target}")
    print(f"Concluído: {converted} convertidos; {skipped} existentes preservados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
