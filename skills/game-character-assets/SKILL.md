---
name: game-character-assets
description: Plan, generate, repair, and integrate consistent 2D game character animation packs, including identity, pivots, state transitions and source provenance.
---

# Game character assets

Inspect the target game's asset loader, existing character contract and project instructions. Preserve user-selected style and authoring method. Characters may be humanoids, creatures, vehicles or machines; do not assume standing feet, a fixed canvas, six-frame clips, four directions or any particular engine.

For identity, coverage and motion planning, read [character production](references/production.md). For runtime delivery, read [integration](references/integration.md). Use [the contract template](assets/character-contract.json) to record choices, adapting it to existing consumers rather than replacing working schemas.

Establish a canonical silhouette, proportions, palette and asymmetric details before animation. Prove the primary idle/locomotion and one requested action before expanding a new pack. Narrow repairs can target the failed clip directly. Preserve raw sources, exact prompts and all derivation decisions.

Use the optional companion sprite-animation-maker skill for slicing, manifests and contact sheets when installed. This skill does not depend on it: existing project tooling can provide equivalent deterministic packaging. If no image-generation or authoring capability is available, complete the contract and processing work possible from existing art and identify missing source work.

Review real motion and transitions at intended game scale. A constant pivot is not constant pose height; crouching, flight and recoil should retain intentional movement. Opposite views require separate art when mirroring changes equipment, text, markings or lighting incorrectly. Record reversed, reused and mirrored frames separately from generated frames.

Report requested and completed coverage, provenance, packaging, technical checks, visual findings and integration status separately. Concept approval does not imply animation or runtime acceptance.
