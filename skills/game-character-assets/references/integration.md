# Consumer integration

Generic delivery consists of PNG frames/sheet plus a documented JSON contract. Choose a native exporter only when the target project supplies one or the task explicitly includes building it. The package does not implement Unity, Godot, Phaser or Aseprite exporters.

Record timing in one authoritative place. Include per-frame durations where needed, loop versus one-shot, state meanings, pivot units and any distance-driven stride. For Godot SpriteFrames, relative frame durations and animation FPS jointly determine playback time; do not copy milliseconds into relative-duration fields. For Unity, specify pivot and pixels-per-unit; for web atlases, preserve trimmed-frame offsets. Verify against the actual consumer and current engine documentation when implementing an adapter.

Match animation names to controllers without forcing every character to perform the same action. Review all requested transition chains and directions in a minimal project-native scene. Record engine/version, asset revision/hash and the actual checks performed. Check packaged output when packaging is in scope, because editor success alone does not prove exported assets are present.
