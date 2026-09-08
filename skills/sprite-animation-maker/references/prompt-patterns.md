# Prompt Patterns

Use these as compact starting points. Replace bracketed fields and keep only constraints that matter.

## Base Sprite

```text
Create a clean 2D game sprite reference for [character]. [Style/view].
Identity: [shape, face, palette, clothing, markings, prop].
Readable silhouette at the intended game scale; preserve [project rendering and edge treatment].
Single full-body neutral pose, centered, transparent background or flat [chroma] background.
No scenery, text, symbols, shadows, glow, UI, or frame grid.
```

## Animation Row

```text
Create a [frame-count]-frame horizontal sprite animation row for [state].
Use the attached canonical character reference exactly.
Preserve identity: [identity lock].
Camera/view: [side-view/top-down/isometric/front].
Frames must be evenly spaced, separated, complete, and centered in their slots.
Flat removable [chroma] background or transparent background.
No text, frame numbers, guide marks, shadows, scenery, motion trails, floating effects, or cropped limbs.
```

## Repair Row

```text
Repair only the [state] row for this sprite set.
Use the attached canonical reference and preserve the approved identity exactly.
Fix: [specific issue].
Keep the same frame count, view angle, scale, background, and row layout.
Do not redesign the character or add new props/effects.
```

## Identity Lock Checklist

Include only visible traits that must persist:

- head/body shape and proportions
- eyes, mouth, expression style, ears/horns/hair
- palette and major material colors
- outfit, armor, markings, scars, patches, accessories
- prop shape and which hand/side holds it
- outline thickness and rendering style
