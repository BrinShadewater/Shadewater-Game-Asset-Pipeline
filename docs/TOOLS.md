# 🔧 Offline tool guide

Run from the repository root using a Python environment with the requirements installed. All tools also accept absolute paths. Use new output paths to preserve prior work.

## Clean a pale background

```sh
python skills/game-environment-assets/scripts/clean_asset.py art/raw.png work/cleaned.png
```

This preserves the original canvas and removes exterior-connected pale neutral pixels. Use `--clear-gap X Y` for an explicitly reviewed enclosed background gap; repeat for multiple gaps. It is unsuitable for arbitrary black backgrounds or semantic masking.

Opt into square normalization explicitly:

```sh
python skills/game-environment-assets/scripts/clean_asset.py art/raw.png work/fitted.png --size 512 --margin 8
```

Normalization crops to visible bounds, fits proportionally using nearest-neighbour sampling, and centres in a square. It changes registration and can change pixel clusters at noninteger scales. Use a project-appropriate authoring resampler for painted edges. `--keep-canvas` overrides normalization if both options are present.

## Slice a strip and make a usable manifest

```sh
python skills/sprite-animation-maker/scripts/slice_strip.py --input art/fox-idle.png --output-dir work/fox/frames --frame-width 80 --frame-height 64 --frames 4 --state idle --fps 8 --manifest work/fox/manifest.json
python skills/sprite-animation-maker/scripts/validate_sprite_manifest.py --manifest work/fox/manifest.json
python skills/sprite-animation-maker/scripts/make_contact_sheet.py --manifest work/fox/manifest.json --output work/fox/contact-sheet.png --scale 2
```

The input must contain uniform horizontal cells. `--x`, `--y` and `--spacing` describe margins and gaps. The slicer doesn't infer pose boundaries. `--one-shot` writes `loop: false`; default playback is looping at 8 FPS.

The optional manifest is directly usable by both tools. Paths are relative to the manifest, so moving the whole asset folder together preserves frame references. If source art is elsewhere, keep its relative placement too. Sources and outputs must be on the same drive for a relocatable manifest on Windows.

```json
{
  "name": "fox",
  "frameWidth": 80,
  "frameHeight": 64,
  "states": [{
    "id": "idle",
    "frameCount": 2,
    "fps": 8,
    "loop": true,
    "frameFiles": ["frames/idle_000.png", "frames/idle_001.png"]
  }]
}
```

This two-frame example illustrates the schema; use every actual frame produced by your command. Add additional state objects when combining animations. The character skill's planning template is a separate brief, not this packaging schema.

The validator fails missing/empty frames, wrong dimensions, count mismatches, duplicate/missing state IDs and invalid supplied FPS/loop values. Coverage above 90%, edge contact, strong occupancy changes and centre drift are warnings for review. Default drift tolerance is 35%; pass `--max-center-drift 0.15` for a stricter idle check. Thresholds are fractions from 0 to 1. Timing quality, pivot correctness and identity still require review.

## Audit saved sources

```sh
python skills/game-environment-assets/scripts/audit_sources.py sources.json work/review-v1 --root .
```

The ledger is a nonempty array. `id`, `source`, `sha256` and `stage` are required. Paths are relative to `--root`, not to the ledger file. Revisions retain their original hashes; `selected_source` chooses which recorded source appears on the sheet.

```json
[
  {
    "id": "workbench",
    "source": "art/workbench-v1.png",
    "sha256": "<actual SHA-256 of v1>",
    "stage": "cleaned",
    "revisions": [{
      "source": "art/workbench-v2.png",
      "sha256": "<actual SHA-256 of v2>"
    }],
    "selected_source": "art/workbench-v2.png"
  }
]
```

Compute a hash with `python -c "import hashlib; print(hashlib.sha256(open('art/workbench-v1.png','rb').read()).hexdigest())"`. The demo creates a working ledger automatically. Prompts, reference roles and review notes can be extra fields; the helper checks source integrity, not those editorial records.

The audit rejects changed hashes, missing selected versions, duplicate IDs, paths outside the project root and Git LFS pointers. Its sheet fits images into cells; it is not an equal-world-scale view. The JSON report records pixel dimensions and alpha coverage, with geometry/runtime explicitly unevaluated.

## Register visible alpha

```sh
python skills/game-environment-assets/scripts/register_alpha_silhouette.py work/cleaned.png work/registration.json --threshold 128 --min-area 16 --simplify 1
```

Coordinates are source pixels. Filtering and simplification can remove thin features, so review the polygons before applying them. Output includes dimensions, hash, threshold, bounds and polygon pieces. The raster stays unchanged. No semantic collision, engine resource or 3D mesh is created.
