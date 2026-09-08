# Engine Profiles

Use the project's existing loader conventions when available. These profiles are defaults for new or unclear projects.

## Generic

Output:

- `final/spritesheet.png` or `.webp`
- `final/manifest.json`
- `frames/<state>/<state>_000.png`
- `qa/contact-sheet.png`

Use fixed-size frames unless a project explicitly prefers packed atlases.

## Phaser

Phaser supports fixed-size spritesheets and texture atlases. Prefer:

- fixed grid when every frame has the same dimensions and spacing
- atlas JSON when frames are trimmed, packed, or irregular

Record:

- texture key
- frame dimensions or frame names
- animation keys
- fps/frameRate
- repeat/loop behavior

## Godot

Godot `AnimatedSprite2D` uses a `SpriteFrames` resource. Prefer:

- individual PNG frames per animation for simple imports
- fixed sheets when the project already slices sheets

Record:

- animation names
- fps
- loop flag
- frame order
- pivot/anchor assumptions

## Unity

Unity sprite workflows depend on import settings. Prefer:

- PNG sheet or frame folder
- stable fixed dimensions
- consistent pivot and pixels-per-unit notes

Record:

- Sprite Mode assumption, usually Multiple for sheets
- pixels per unit
- pivot, such as bottom-center or center
- compression/filtering assumptions, especially point filtering for pixel art

## Aseprite

Use Aseprite as interchange when the user wants editable sprite animation files or already has `.aseprite` sources.

Useful CLI concepts:

- `--sheet` writes spritesheet image output
- `--data` writes JSON metadata
- `--sheet-type` can be horizontal, vertical, rows, columns, or packed

Do not require Aseprite for normal generated assets.

## TexturePacker

Use TexturePacker when a project wants engine-specific atlas data or already has `.tps` config.

Preferred flow:

1. Generate and clean individual frames.
2. Validate frame folders.
3. Run TexturePacker with the project's format/config.
4. Keep the unpacked frames and manifest alongside the packed output.
