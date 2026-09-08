#!/usr/bin/env python
"""Slice a uniform horizontal sprite strip into individual frames."""

from __future__ import annotations

import argparse
import json
import re
import os
from pathlib import Path

from PIL import Image


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Source horizontal strip image.")
    parser.add_argument("--output-dir", required=True, type=Path, help="Directory for sliced frames.")
    parser.add_argument("--frame-width", required=True, type=int)
    parser.add_argument("--frame-height", required=True, type=int)
    parser.add_argument("--frames", required=True, type=int, help="Number of frames to slice.")
    parser.add_argument("--state", required=True, help="Animation state id for frame names.")
    parser.add_argument("--x", type=int, default=0, help="Starting x offset.")
    parser.add_argument("--y", type=int, default=0, help="Starting y offset.")
    parser.add_argument("--spacing", type=int, default=0, help="Pixels between frames.")
    parser.add_argument("--manifest", type=Path, help="Optional portable manifest accepted by the validator and contact-sheet tool.")
    parser.add_argument("--fps", type=float, default=8, help="Playback frames per second (default: 8).")
    parser.add_argument("--one-shot", action="store_true", help="Mark the animation as non-looping.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if min(args.frame_width, args.frame_height, args.frames) <= 0 or min(args.x, args.y, args.spacing) < 0:
        raise SystemExit("Dimensions/count must be positive; offsets/spacing nonnegative")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.state):
        raise SystemExit("State must contain only letters, digits, underscores or hyphens")
    if not 0 < args.fps < float('inf'):
        raise SystemExit("FPS must be finite and positive")
    targets = [args.output_dir / f"{args.state}_{i:03d}.png" for i in range(args.frames)]
    if args.manifest:
        targets.append(args.manifest)
    if len({p.resolve() for p in targets}) != len(targets):
        raise SystemExit("Output paths overlap; choose separate manifest and frame destinations")
    if any(p.exists() for p in targets):
        raise SystemExit("Output exists; choose a new destination")
    image = Image.open(args.input).convert("RGBA")
    required_width = args.x + args.frames * args.frame_width + (args.frames - 1) * args.spacing
    required_height = args.y + args.frame_height
    if image.width < required_width or image.height < required_height:
        raise SystemExit(
            f"strip too small: got {image.width}x{image.height}, need at least "
            f"{required_width}x{required_height}"
        )

    # Validate relocatable paths before writing anything (different Windows drives fail).
    manifest_frames = None
    if args.manifest:
        try:
            manifest_frames = [Path(os.path.relpath(p.resolve(), args.manifest.parent.resolve())).as_posix() for p in targets[:args.frames]]
            source_path = Path(os.path.relpath(args.input.resolve(), args.manifest.parent.resolve())).as_posix()
        except ValueError as error:
            raise SystemExit("Keep sources, frames and manifest on the same drive") from error

    args.output_dir.mkdir(parents=True, exist_ok=True)
    frame_paths = []
    for index in range(args.frames):
        left = args.x + index * (args.frame_width + args.spacing)
        box = (left, args.y, left + args.frame_width, args.y + args.frame_height)
        frame = image.crop(box)
        path = args.output_dir / f"{args.state}_{index:03d}.png"
        frame.save(path)
        frame_paths.append(str(path))

    if args.manifest:
        args.manifest.parent.mkdir(parents=True, exist_ok=True)
        args.manifest.write_text(
            json.dumps(
                {
                    "name": args.state,
                    "frameWidth": args.frame_width,
                    "frameHeight": args.frame_height,
                    "states": [{"id": args.state, "frameCount": args.frames,
                                "fps": args.fps, "loop": not args.one_shot,
                                "source": source_path, "frameFiles": manifest_frames}],
                },
                indent=2,
            ),
            encoding="utf-8",
        )

    print(f"sliced {len(frame_paths)} frames into {args.output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
