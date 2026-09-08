#!/usr/bin/env python
"""Create a contact sheet from a sprite manifest."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--scale", type=int, default=1)
    parser.add_argument("--padding", type=int, default=8)
    return parser.parse_args()


def state_frames(manifest: dict, base: Path) -> list[tuple[str, list[Path]]]:
    states = []
    for state in manifest.get("states", []):
        state_id = state.get("id")
        frames = state.get("frameFiles") or state.get("frames")
        if not state_id or not isinstance(frames, list) or not frames:
            raise ValueError("Each state needs an id and a non-empty frame list")
        states.append((state_id, [(base / frame).resolve() if not Path(frame).is_absolute() else Path(frame) for frame in frames]))
    return states


def main() -> int:
    args = parse_args()
    if args.scale <= 0 or args.padding < 0:
        raise SystemExit("Scale must be positive and padding nonnegative")
    if args.output.exists():
        raise SystemExit("Output exists; choose a new contact-sheet revision")
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    base = args.manifest.parent
    states = state_frames(manifest, base)
    if not states:
        raise SystemExit("manifest has no states with frameFiles/frames arrays")

    frame_width = int(manifest.get("frameWidth", 0))
    frame_height = int(manifest.get("frameHeight", 0))
    if frame_width <= 0 or frame_height <= 0:
        first = Image.open(states[0][1][0])
        frame_width, frame_height = first.size

    label_width = 160
    pad = args.padding
    scaled_w = frame_width * args.scale
    scaled_h = frame_height * args.scale
    max_frames = max(len(frames) for _, frames in states)
    sheet_w = label_width + pad + max_frames * (scaled_w + pad) + pad
    sheet_h = pad + len(states) * (scaled_h + 28 + pad)

    sheet = Image.new("RGBA", (sheet_w, sheet_h), (250, 250, 250, 255))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    y = pad
    for state_id, frames in states:
        draw.text((pad, y + 4), state_id, fill=(20, 20, 20), font=font)
        x = label_width + pad
        for index, path in enumerate(frames):
            if not path.exists():
                raise SystemExit(f"missing frame: {path}")
            frame = Image.open(path).convert("RGBA")
            if frame.size != (frame_width, frame_height):
                raise SystemExit(f"bad size for {path}: {frame.size}, expected {(frame_width, frame_height)}")
            if args.scale != 1:
                frame = frame.resize((scaled_w, scaled_h), Image.Resampling.NEAREST)
            draw.rectangle((x - 1, y - 1, x + scaled_w, y + scaled_h), outline=(180, 180, 180, 255))
            sheet.alpha_composite(frame, (x, y))
            draw.text((x, y + scaled_h + 3), str(index), fill=(80, 80, 80), font=font)
            x += scaled_w + pad
        y += scaled_h + 28 + pad

    args.output.parent.mkdir(parents=True, exist_ok=True)
    sheet.convert("RGB").save(args.output)
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
