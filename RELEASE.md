# 🧪 Shadewater Game Asset Pipeline — 0.1.0

Initial public toolkit, prepared 2026-09-07. The repository contains the reusable workflow and extracted processing helpers, with project-specific game content excluded.

Local validation performed on Windows with Python 3.14.2:

- Thirteen automated regression tests passed, including cleanup boundaries, enclosed gaps, aspect and canvas preservation, overwrite refusal, invalid slicing, source tampering, opaque-alpha rejection, manifest relocation, invalid playback metadata and colliding output paths.
- Offline demo passed: cleanup, alpha registration, four sliced frames, sprite validation with zero errors/warnings, sprite contact sheet and source audit.
- All three SKILL.md files passed the skill-creator structural validator.

The [CI workflow](https://github.com/BrinShadewater/Shadewater-Game-Asset-Pipeline/actions/workflows/check.yml) runs the tests, package-integrity checks and demo on Windows/Linux and Python 3.10/3.12. Consult the run for the commit you use. No live generation, native engine integration or independent agent behaviour evaluation was performed. The synthetic demo establishes processing behaviour, not art quality.

Review cases for future behavioral evaluation:

1. Painted side-view animal: preserve style and rectangular dimensions; avoid fixed humanoid feet or compulsory four-direction coverage.
2. Asymmetric top-down character: do not mirror a one-sided tool without reviewing identity.
3. Isometric workshop: preserve shared anchors; derive circulation from actual entrances and avoid automatic cross aisles.
4. Single-clip repair: retain other accepted frames and account for shared palette changes.
5. No generation provider: process existing sources and report missing visual authoring without inventing production artwork locally.

MIT reuse terms are included for this toolkit. BrineSpace assets and game content are not part of the release.
