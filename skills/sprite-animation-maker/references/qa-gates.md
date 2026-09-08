# QA Gates

Deterministic QA catches asset-pipeline problems. Visual QA catches art problems. Use both.

## Blocking Script Errors

Fail the asset before handoff when:

- manifest JSON is invalid
- referenced frame files are missing
- frame dimensions do not match manifest dimensions
- a frame is empty or nearly empty
- state IDs are missing or duplicated
- supplied FPS is nonpositive/nonfinite, or loop is not a boolean

## Warnings Requiring Visual Review

Investigate when:

- frame occupancy changes dramatically inside one animation
- alpha coverage exceeds the configured maximum (90% by default)
- bounding boxes shift more than expected for idle or UI loops
- frames touch canvas edges
- source rows have unexpected extra pixels in margins
- generated frames have no alpha even though the requested output is transparent

## Always Visual Review

Reject rows when:

- character identity drifts
- style, palette, outfit, prop, or face changes
- body scale changes incoherently between frames
- limbs are cropped
- frames overlap or slot boundaries are visible
- text, symbols, guide marks, shadows, scenery, detached effects, or motion trails appear

## Suggested Thresholds

Defaults used by the scripts are intentionally conservative:

- minimum non-transparent coverage: 0.5% of frame pixels
- maximum non-transparent coverage: 90% of frame pixels
- bounding-box center drift: 35% of frame width/height by default
- optional stricter idle/UI review: pass `--max-center-drift 0.15`

Override thresholds when the animation intentionally moves across the cell, such as jumps, knockbacks, lunges, or squash/stretch effects.
