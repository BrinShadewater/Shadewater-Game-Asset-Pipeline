# Geometry, composition and engine integration

Take footprints, entrances, sockets, tile bounds and transforms from the game data or an explicit contract. Do not infer geometry from filenames or existing illustrations. Test seams, rotations, adjacent tiles and entrances actually used by this game. Isometric, orthographic and side-view coordinates are different contracts.

For modular scenes, separate shell/background, furniture, occluders, doors and state effects when the renderer needs those layers. Share source-canvas transforms. Record local anchors, draw order, collision footprints and interaction approach points independently. A silhouette describes visible pixels, not automatically walkability or depth.

Compose activity areas first: a work surface supports its tools; a workstation needs reachable controls; a tall object needs intentional occlusion. Derive circulation from real entrances and goals rather than reserving the same cross-shaped aisle everywhere. Use stable prop IDs rather than array-order placements.

Animated machinery should share registration across states. Place effects in local coordinates and transform them with the parent. Verify that offline, paused and hidden states behave as the project specifies. Do not introduce new mechanics merely because an illustration suggests them.

Check the relevant consumers: world placement, inventory/card previews, alternate art, tiles and exports. Preserve project-native import conventions. Godot projects may need resource UID pairs and res:// paths; Unity or web projects have different asset metadata. This package does not provide engine exporters or collision generation.
