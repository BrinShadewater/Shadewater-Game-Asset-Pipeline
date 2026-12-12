# 📦 Getting started

## Run the offline demo

Extract the [release ZIP](https://github.com/BrinShadewater/Shadewater-Game-Asset-Pipeline/releases/latest) or clone the repository, then create a virtual environment using the [README commands](../README.md#-try-it-without-an-agent). `requirements.txt` installs Pillow, NumPy and Shapely. Only alpha registration needs NumPy and Shapely; the other image helpers need Pillow.

Use the environment's Python executable for every command. This avoids accidentally installing dependencies into one interpreter and running another.

```sh
python examples/run_demo.py --output work/demo
```

Replace `python` with `.venv/bin/python` on macOS/Linux or `.\.venv\Scripts\python.exe` in PowerShell if your environment isn't activated.

The output folder must be new. The demo writes synthetic inputs, cleaned art, registered polygons, four sprite frames, `manifest.json`, sprite and source contact sheets, `sources.json` and `source-review/audit.json`. It refuses to reuse an existing demo directory.

## Install the skills

There are three skill folders inside `skills/`. Install only the ones you need. Copy the **whole folder**; copying `SKILL.md` alone loses the references and helper scripts.

For Codex, use its configured skills directory (`$CODEX_HOME/skills` if customised, otherwise commonly `~/.codex/skills`). For Claude Code, use your configured skills directory, commonly `~/.claude/skills`. Start a fresh session after copying. Other agents can read the skill files directly; discovery and invocation depend on the host.

The commands below install the environment skill into the default Codex location. Replace the final folder name for another skill. If you already have that folder, compare and back up your copy before updating it.

**PowerShell, from the repository root:**

```powershell
$skillDestination = Join-Path $HOME '.codex/skills/game-environment-assets'
if (Test-Path -LiteralPath $skillDestination) {
    throw 'Skill already exists; compare your copy before updating.'
}
New-Item -ItemType Directory -Force (Split-Path $skillDestination) | Out-Null
Copy-Item -LiteralPath 'skills/game-environment-assets' -Destination $skillDestination -Recurse
```

**macOS/Linux:**

```sh
python -c "from pathlib import Path; import shutil; shutil.copytree('skills/game-environment-assets', Path.home() / '.codex/skills/game-environment-assets')"
```

The Python copy command refuses an existing destination. For Claude Code's default directory, change `.codex` to `.claude`. If your agent uses a custom location, use that location instead.

Dependencies belong to the Python environment that will execute the helpers. Copying a skill doesn't install packages, configure an image service or modify your game.

## Your first real asset

1. Open your game project in your agent and ask it to use the relevant skill.
2. Supply a reference or describe the asset, its style, camera and intended use. Existing project conventions can answer the technical details.
3. Start with one useful asset or animation. Review its identity and geometry before expanding the set.
4. Keep source, output and review paths together. Ask for technical results and visual findings separately.

## Common snags

| Symptom | Check |
|---|---|
| `No module named PIL`, `numpy` or `shapely` | Install requirements with the same Python executable you use to run the tool |
| Output already exists | Use a new revision or demo directory; keep the previous evidence |
| Checkerboard remains after cleanup | It may be painted into the image; the cleaner only removes matching exterior-connected pixels |
| Source hash mismatch | Identify the new revision and update the ledger intentionally; don't overwrite historical hashes |
| Skill isn't selected | Verify the complete folder is in your host's configured location and start a fresh session |
| No image provider available | Use existing artwork for processing, or connect your chosen authoring capability |

For CLI examples and file formats, continue to [Tools](TOOLS.md).
