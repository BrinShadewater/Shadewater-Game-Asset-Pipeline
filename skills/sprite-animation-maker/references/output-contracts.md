# Output Contracts

Use the project contract when one exists. Otherwise choose explicit defaults and record them.

## Folder Shape

```text
sprite-run/
  references/
  prompts/
  generated/
  frames/
  final/
    spritesheet.png
    spritesheet.webp
    manifest.json
  qa/
    contact-sheet.png
    previews/
```

## Manifest Fields

```json
{
  "name": "character-slug",
  "style": "side-view pixel-art-adjacent",
  "frameWidth": 128,
  "frameHeight": 128,
  "background": "transparent",
  "pivot": "bottom-center",
  "states": [
    {
      "id": "idle",
      "frameCount": 2,
      "fps": 8,
      "loop": true,
      "frameFiles": [
        "../frames/idle/idle_000.png",
        "../frames/idle/idle_001.png"
      ],
      "source": "../generated/idle.png",
      "mirroredFrom": null,
      "notes": "approved identity match"
    }
  ]
}
```

## Naming

Prefer lowercase kebab-case for portable assets:

```text
<character>-base.png
<character>-idle-strip.png
<character>-run-right-strip.png
<character>-spritesheet.png
<character>-manifest.json
```

When importing into an existing engine or repo, match its naming style instead.

## Suggested Defaults

- Small web game: 96x96 or 128x128 frames, PNG spritesheet, JSON manifest.
- Pixel-art prototype: 64x64 or 96x96 frames, nearest-neighbor scaling, limited palette.
- Chibi mascot: 128x128 or 192x192 frames, clean outline, readable face.
- UI reaction loops: 128x128 or 192x192 frames, 4-8 frames per state.

Record any skipped preview generation and why, especially if `ffmpeg` or the project engine is unavailable.

## QA Script Compatibility

The bundled QA scripts expect:

- top-level `frameWidth` and `frameHeight`
- `states` array
- each state to contain `id` and either `frameFiles` or `frames`
- optional `frameCount`, `fps`, `loop`, `mirroredFrom`, and `notes`

Frame paths may be absolute or relative to the manifest file.

The slicer's optional `--manifest` output uses this schema for one state, with relative frame/source paths, `--fps` playback timing and `--one-shot` for non-looping actions. Combine state entries when building a larger pack. The validator checks basic FPS and loop types, not engine playback or custom per-frame timing fields.
