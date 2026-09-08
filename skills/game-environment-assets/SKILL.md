---
name: game-environment-assets
description: Create, repair, package, or integrate 2D game room, prop, tile, terrain, and scenery assets with consistent geometry and traceable sources.
---

# Game environment assets

Read the target project's instructions and asset consumer before choosing dimensions, camera, style, file formats or coordinate conventions. This skill supplies a production workflow, not a fixed game aesthetic. Use the user's chosen authoring method; generation requires an available provider, while the bundled processing tools run offline.

Establish a brief using [the asset contract](assets/asset-contract.json) and [visual direction template](assets/visual-direction.md). Replace example values with the project's actual contract. Existing loaders and accepted art take precedence. Record a named expected-asset ledger before batching, including deliberate omissions.

For production and repairs, read [production](references/production.md). For layered rooms, props, tile seams and runtime placement, read [geometry](references/geometry.md). For exact helper commands and their limits, read [tools](references/tools.md). Paths to bundled scripts are relative to this skill directory; project data paths belong to the user's project.

Keep style, layout and subject references distinct. Prove a representative asset against real geometry before expanding a set. A prompt cannot lock a doorway or a tile seam. Save raw sources, exact prompts, hashes and revisions immediately; repair the smallest failed region without silently changing accepted work.

Review full resolution and actual game scale. Check alpha pixels rather than trusting a checkerboard appearance. Keep generated, cleaned, geometry-reviewed, integrated and runtime-verified status separate; successful hash or dimension checks are not visual approval. Rebuild packaging from saved sources without re-generating art.

Preserve requested scope: concept art does not require integration, and a prop repair does not require redesigning its room. Use a character workflow only when character identity or motion changes. At handoff, report delivered IDs, source and output locations, reviews actually performed, and missing coverage or unavailable capabilities.
