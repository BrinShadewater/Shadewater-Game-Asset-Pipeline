#!/usr/bin/env python
"""Validate a sprite animation manifest and frame geometry."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from PIL import Image


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--min-coverage", type=float, default=0.005)
    parser.add_argument("--max-coverage", type=float, default=0.90)
    parser.add_argument("--max-center-drift", type=float, default=0.35)
    return parser.parse_args()


def resolve_path(base: Path, value: str) -> Path:
    path = Path(value)
    return path if path.is_absolute() else (base / path).resolve()


def alpha_bbox(image: Image.Image) -> tuple[int, int, int, int] | None:
    return image.getchannel("A").getbbox()


def coverage_and_center(image: Image.Image) -> tuple[float, tuple[float, float] | None, tuple[int, int, int, int] | None]:
    bbox = alpha_bbox(image)
    if bbox is None:
        return 0.0, None, None
    alpha = image.getchannel("A")
    histogram = alpha.histogram()
    nonzero = sum(histogram[1:])
    coverage = nonzero / float(image.width * image.height)
    left, top, right, bottom = bbox
    center = ((left + right) / 2.0, (top + bottom) / 2.0)
    return coverage, center, bbox


def main() -> int:
    args = parse_args()
    if not (0 <= args.min_coverage <= args.max_coverage <= 1) or not (0 <= args.max_center_drift <= 1):
        raise SystemExit("Coverage and drift thresholds must be between 0 and 1; minimum cannot exceed maximum")
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    base = args.manifest.parent
    if not isinstance(manifest, dict):
        raise SystemExit("manifest must be an object")
    width = manifest.get("frameWidth", 0)
    height = manifest.get("frameHeight", 0)
    if any(type(n) is not int or n <= 0 for n in (width, height)):
        raise SystemExit("manifest must define positive frameWidth and frameHeight")

    errors: list[str] = []
    warnings: list[str] = []
    states = manifest.get("states")
    if not isinstance(states, list) or not states:
        errors.append("manifest must contain a non-empty states array")
        states = []

    seen_ids = set()
    for state in states:
        if not isinstance(state, dict):
            errors.append("Each state must be an object")
            continue
        state_id = state.get("id", "<unknown>")
        if not isinstance(state_id, str) or not state_id or state_id == "<unknown>":
            errors.append("Each state needs a non-empty string id")
            continue
        if state_id in seen_ids:
            errors.append(f"{state_id}: duplicate state id")
        seen_ids.add(state_id)
        fps = state.get("fps")
        if "fps" in state and (isinstance(fps, bool) or not isinstance(fps, (int, float)) or not math.isfinite(fps) or fps <= 0):
            errors.append(f"{state_id}: fps must be finite and positive")
        if "loop" in state and not isinstance(state["loop"], bool):
            errors.append(f"{state_id}: loop must be a boolean")
        frames = state.get("frameFiles") or state.get("frames")
        expected_count = state.get("frameCount")
        if not isinstance(frames, list) or not frames:
            errors.append(f"{state_id}: missing frameFiles/frames array")
            continue
        if "frameCount" in state and (type(expected_count) is not int or expected_count != len(frames)):
            errors.append(f"{state_id}: frameCount {expected_count} does not match {len(frames)} files")

        centers: list[tuple[float, float]] = []
        coverages: list[float] = []
        for frame_value in frames:
            path = resolve_path(base, str(frame_value))
            if not path.exists():
                errors.append(f"{state_id}: missing frame {path}")
                continue
            image = Image.open(path).convert("RGBA")
            if image.size != (width, height):
                errors.append(f"{state_id}: {path} is {image.size}, expected {(width, height)}")
                continue
            coverage, center, bbox = coverage_and_center(image)
            coverages.append(coverage)
            if center is not None:
                centers.append(center)
            if center is None or coverage < args.min_coverage:
                errors.append(f"{state_id}: {path.name} is empty or nearly empty ({coverage:.3%})")
            if coverage > args.max_coverage:
                warnings.append(f"{state_id}: {path.name} fills most of the frame ({coverage:.1%})")
            if bbox:
                left, top, right, bottom = bbox
                if left == 0 or top == 0 or right == width or bottom == height:
                    warnings.append(f"{state_id}: {path.name} touches a frame edge")

        if centers:
            avg_x = sum(x for x, _ in centers) / len(centers)
            avg_y = sum(y for _, y in centers) / len(centers)
            max_dx = max(abs(x - avg_x) / width for x, _ in centers)
            max_dy = max(abs(y - avg_y) / height for _, y in centers)
            if max(max_dx, max_dy) > args.max_center_drift:
                warnings.append(
                    f"{state_id}: center drift is high ({max(max_dx, max_dy):.1%}); "
                    "check if this is intentional motion"
                )
        if coverages and max(coverages) > 0:
            ratio = min(coverages) / max(coverages)
            if ratio < 0.35:
                warnings.append(f"{state_id}: frame occupancy varies strongly; check for scale drift")

    result = {"errors": errors, "warnings": warnings}
    print(json.dumps(result, indent=2))
    if errors:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
