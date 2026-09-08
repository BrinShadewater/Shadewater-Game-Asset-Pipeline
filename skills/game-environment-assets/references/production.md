# Production and repair

Define camera, scale, palette/material language, alpha policy, footprint and consumer first. Make department, faction, biome and condition optional project axes; do not equate every damaged asset with the same palette or every room with the same furniture.

Use one asset per visual source when that improves repairability. Compare accepted references at the same intended scale. Keep raw outputs and exact prompts with reference roles, generation method/model when known, actual output size and source hashes. Record reused or derived art separately from newly authored art.

For a repair, reproduce the defect in the actual consumer, save a new revision, and compare changed and unchanged regions. Preserve registration across revisions and animation frames. Tight cropping each component independently changes anchors. Do not stretch artwork to fit gameplay dimensions.

Cleanup is conditional. The bundled helper removes exterior-connected light neutral pixels, which can also remove pale artwork touching that exterior. It is unsuitable for arbitrary black backgrounds, semitransparent edges or semantic masking. Use a reviewed mask or authoring edit for those cases. Nearest-neighbor normalization is optional and can change pixel clusters at noninteger scales; painted assets may need a different resampler in their authoring workflow.

Use source audits to detect changed files and create fit-to-cell previews. These previews are not a same-scale comparison when source dimensions differ. Make a separate game-scale review or use equal-canvas inputs. Preserve rejected candidates and current selections in the ledger.

Deliver editable sources, processed assets, provenance and a review report. Native integration evidence applies only to the exact reviewed revision. A new card image or export hash is not evidence of correct visual placement.
