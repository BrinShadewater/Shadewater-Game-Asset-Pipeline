# 🌊 Shadewater Game Asset Pipeline

![Licence](https://img.shields.io/badge/licence-MIT-blue?style=flat-square) ![Python](https://img.shields.io/badge/python-3.10%2B-3776ab?style=flat-square) ![Agent Skills](https://img.shields.io/badge/agent-skills-d97757?style=flat-square) ![Shadewater Labs](https://img.shields.io/badge/Shadewater%20Labs-%E2%9A%97%EF%B8%8F-6b4fa2?style=flat-square) [![Release](https://img.shields.io/github/v/release/BrinShadewater/Shadewater-Game-Asset-Pipeline?style=flat-square)](https://github.com/BrinShadewater/Shadewater-Game-Asset-Pipeline/releases/latest)

**Make game assets that belong to the same game. Then keep them that way.** 🎮

Three reusable agent skills, six offline Python helpers, and the production habits that keep a character recognisable across animations and a doorway connected to the room it allegedly serves.

Built while making [BrineSpace](https://github.com/BrinShadewater/BrineSpace). Extracted for your platformer, dungeon crawler, strategy game, cosy village, or whatever deeply specific thing has taken over your evenings.

See the [BrineSpace asset pipeline case study](https://shadewaterlabs.com/projects/brinespace/asset-pipeline) for a real room from source art and rotation checks through to the finished asset in-game.

> The goblin has changed boots between frames. We have a process for this. 🧌

**[Read the explainer](docs/EXPLAINER.md)** · **[Get started](docs/GETTING_STARTED.md)** · **[Use the tools](docs/TOOLS.md)** · **[See the checks](https://github.com/BrinShadewater/Shadewater-Game-Asset-Pipeline/actions/workflows/check.yml)**

## 🚀 Try it without an agent

Watch the bottom edge. The little rectangle gets two pixels taller by frame 2, but its feet stay put. On a character, this is where you catch a boot floating above the floor.

![Four enlarged idle frames. The top rises by one pixel, then two, then one. The bottom sits on the same dashed line throughout.](docs/idle-preview.png)

> The demo in the [v0.1.0](https://github.com/BrinShadewater/Shadewater-Game-Asset-Pipeline/releases/tag/v0.1.0) ZIP generates a contact sheet. The annotated preview and [reference sheet](docs/idle-sheet.png) live in this online guide.

**Try the ZIP with Python 3.10+.** Download the versioned ZIP under **Assets** on the [latest release](https://github.com/BrinShadewater/Shadewater-Game-Asset-Pipeline/releases/latest). Extract it and open a terminal beside `requirements.txt`. The demo supplies the artwork. You can leave Git, your game engine and the goblin out of this.

**Windows / PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe examples/run_demo.py --output work/demo
```

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python examples/run_demo.py --output work/demo
```

Compare `work/demo/sprite-contact-sheet.png` with the reference sheet linked above. We enlarged the four 32 × 32 frames above and added a line to make the check easy to see.

Open `work/demo/manifest.json` to see which PNG plays when. The idle loop runs at 8 fps. You'll also find cleaned art, an alpha polygon and a source audit in `work/demo/`. Check the inputs in `work/demo/source-review/source-contact-sheet.png`. Use a fresh output folder for a second run.

<details>
<summary>Prefer a Git checkout?</summary>

```sh
git clone https://github.com/BrinShadewater/Shadewater-Game-Asset-Pipeline.git
cd Shadewater-Game-Asset-Pipeline
```

Run the commands for your operating system above.

</details>

## 🎯 The idea

Making one good image is a lovely start. Making forty assets with the same camera, sensible pivots, working transparency and enough source history to repair number seventeen is where the afternoon goes.

This toolkit gives your agent a repeatable workflow: agree on what the asset must do, keep its visual identity stable, preserve the source, process it predictably, and inspect the result inside the game. Your project supplies the art direction and engine conventions.

The house rule: **a script can verify the pixels. Someone still has to look at the goblin.**

## 🧰 What's in the box

| Skill | What it helps you make |
|---|---|
| [game-environment-assets](skills/game-environment-assets/SKILL.md) 🏘️ | Rooms, props, tiles and scenery with deliberate geometry, shared anchors and traceable sources |
| [game-character-assets](skills/game-character-assets/SKILL.md) 🧙 | Character identities, animation coverage, pivots, transitions and integration contracts |
| [sprite-animation-maker](skills/sprite-animation-maker/SKILL.md) 🎞️ | Animation rows, sliced frames, portable manifests, contact sheets and geometry checks |

**Skills** are instructions an agent reads. **Helpers** are Python programs you can run yourself. You can use either layer without adopting the other.

Each skill folder includes its own references and any scripts it needs. The character skill can use the sprite skill for packaging, or work with a packager your game already has.

## 🔁 From idea to something you can ship

```mermaid
flowchart LR
    A[Define the contract] --> B[Choose references]
    B --> C[Author the sources]
    C --> D[Clean and register]
    D --> E[Review at game scale]
    E --> F[Package and integrate]
    F --> G[Verify in the game]
    E -->|Needs a repair| C
```

A **contract** is the useful stuff written down: camera, dimensions, anchor, required animations, entrances, file format, and which part of the game consumes it. There are [environment](skills/game-environment-assets/assets/asset-contract.json) and [character](skills/game-character-assets/assets/character-contract.json) templates, plus a [visual direction worksheet](skills/game-environment-assets/assets/visual-direction.md).

Raw sources and prompts stay with the work. Accepted revisions stay recoverable. Packaging can be rebuilt offline. Future-you gets a folder with answers in it. 🧾

## 🤖 Give your agent the workflow

Copy the folders you want from `skills/` into your agent's configured skills directory. Keep the complete folder, including `SKILL.md`, `references/`, `scripts/` and `assets/` where present. Codex commonly uses `~/.codex/skills`; Claude Code commonly uses `~/.claude/skills`. See the [installation guide](docs/GETTING_STARTED.md) for copy commands and existing-install handling.

Then give it a real project brief:

> Use $game-character-assets to make a painted fox for my side-view platformer. Match the existing art and loader. I need idle, run and jump, with a consistent ground-contact pivot.

> Use $game-environment-assets to make furniture for a fantasy workshop. Match my isometric camera, preserve the room entrances, and keep tools on surfaces that can actually support them.

> Use $sprite-animation-maker to package these hand-drawn animation strips. Keep the original sources, make a manifest and contact sheet, and check the frame geometry.

The `$skill-name` examples use Codex invocation syntax. In other agents, ask for the skill by name or follow that host's invocation rules. Image generation still needs an available provider; hand-drawn art, rendered sources and existing images work too.

## 🔧 Six helpers, no mystery service

| Helper | Job |
|---|---|
| `clean_asset.py` | Remove exterior-connected pale neutral background; preserve the canvas unless resizing is requested |
| `audit_sources.py` | Verify source hashes and revisions; make an alpha report and review sheet |
| `register_alpha_silhouette.py` | Read alpha into source-pixel polygons without changing the raster |
| `slice_strip.py` | Slice uniform rows and optionally write a relocatable animation manifest |
| `make_contact_sheet.py` | Put animation frames beside each other for review |
| `validate_sprite_manifest.py` | Check files, dimensions, coverage, state IDs and basic playback metadata |

[Commands, schemas and examples →](docs/TOOLS.md)

## 🧭 Where it fits

The workflow adapts to pixel art, painted sprites, top-down worlds, side-view games and isometric scenes. The bundled automation handles **2D raster assets**. Your engine owns its import formats, collision rules and runtime behaviour.

| Included | Bring with your project |
|---|---|
| Production skills and planning templates | Your visual direction and canonical references |
| Offline image processing and review tools | An authoring tool or image-generation provider |
| PNG frames, JSON records and contact sheets | Native engine import/export adapters |
| Tests and a small reproducible demo | Visual acceptance and in-game playtesting |

Cleanup is deliberately specific: pale background removal can also erase pale art connected to that background. Alpha polygons describe visible pixels; they are not automatically collision shapes. Contact sheets reveal problems; they cannot certify smooth motion. The [explainer](docs/EXPLAINER.md) shows how those boundaries work in practice.

## 🧪 Show the working

```sh
python -m unittest discover -s tests -v
python scripts/check_package.py
python examples/run_demo.py --output work/another-demo
```

Run these with your virtual environment's Python. GitHub Actions runs the tests, package checks and demo on Windows and Linux with Python 3.10 and 3.12. [Validation notes](RELEASE.md) separate automated checks from visual and engine review.

## ⚗️ From the Shadewater bench

This grew out of room and character production in BrineSpace: registering props, keeping crew consistent, tracking revisions, and discovering that a transparent-looking background can be very committed to remaining opaque.

The reusable methods and extracted helpers are here. BrineSpace's art, characters, writing and gameplay code stay with the game. [Provenance](PROVENANCE.md) records what was adapted.

Useful neighbours: [Webp Me Daddy](https://github.com/BrinShadewater/Webp-Me-Daddy-Skill) 🖼️ for website image delivery, and [Transparent GIF Loop](https://github.com/BrinShadewater/Transparent-Gif-Loop-Skill) 🎞️ for matte removal and loop cleanup. They are separate tools, not required dependencies.

## 📄 Licence & contributions

**MIT.** Use the toolkit in personal or commercial projects, adapt it, and share improvements. The licence covers this toolkit; your source art, references and generated outputs retain their own applicable terms. See [LICENSE](LICENSE).

Found a repeatable failure? [Report a bug](https://github.com/BrinShadewater/Shadewater-Game-Asset-Pipeline/issues/new?template=bug_report.md) with a small example you can share. For a security concern, [report it privately](SECURITY.md). [Contributing guide →](CONTRIBUTING.md)

<sub>Built at <a href="https://shadewaterlabs.com/">Shadewater Labs</a> ⚗️ · Keep the sources. Check the pivots. Look at the goblin.</sub>
