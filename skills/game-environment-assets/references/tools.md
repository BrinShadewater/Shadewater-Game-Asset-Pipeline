# Offline helpers

Python 3.10+ and Pillow are required. Alpha registration additionally uses NumPy and Shapely. Run from any working directory, substituting actual script and data paths. Outputs must be new paths.

```sh
python <skill>/scripts/clean_asset.py raw.png cleaned.png
python <skill>/scripts/clean_asset.py raw.png fitted.png --size 512 --margin 8
python <skill>/scripts/audit_sources.py sources.json review-v1 --root /path/to/project
python <skill>/scripts/register_alpha_silhouette.py cleaned.png registration.json --threshold 128 --min-area 16 --simplify 1
```

Cleanup preserves the source canvas unless --size is provided. --clear-gap X Y may be repeated for explicitly reviewed enclosed light-background gaps. --keep-canvas preserves coordinates even if --size is supplied. Do not normalize a registered layer independently of its siblings.

The source ledger is a nonempty JSON array. Each entry has id, source (relative to --root), sha256, and stage. Optional revisions is an array of source/sha256 records. selected_source must name one recorded source; otherwise source is selected. Extra prompt/reference/review fields are preserved in your input ledger but not validated by this tool. See the repository demo for a working ledger.

Registration emits source-pixel polygons and hashes without modifying the raster. Threshold, area filtering and simplification can remove thin features; inspect the result before using it for occlusion. It does not generate semantic collision, a mesh, or a native engine resource.
