# 🧭 A good image is the beginning

Imagine you're making a small game about a fox who runs a workshop. You have a beautiful fox, a beautiful workbench, and a beautiful room.

Then the fox walks. Its satchel changes sides. The bench covers the only door. The room has a checkerboard background baked into the image. All three looked excellent in the chat window.

**Shadewater Game Asset Pipeline helps turn those individual successes into assets that work together.** It gives an agent a production method and gives you local tools for the parts a script can reliably check.

## 🧠 Two layers, different jobs

| Layer | Makes decisions about | Produces |
|---|---|---|
| Agent skills | Identity, camera, scope, reference roles, review and integration | A project-specific plan and a documented production process |
| Python helpers | Pixel operations, file geometry, hashes and manifests | Repeatable outputs and technical evidence |

The agent uses whatever authoring capability is available: image generation, existing rendered sources, or your own artwork. The Python helpers operate on those saved sources. They make no generation-service calls.

A skill cannot grant access to an image model or an engine. If those capabilities are missing, it should say which part remains undone and still complete useful work from the sources you have.

## 📐 First, agree on the asset

For the fox, the contract might specify a side-view camera, an 80 × 64 frame, a ground-contact anchor, a satchel on its left hip, three animation states and a PNG-frame loader. Those numbers belong to this fox in this game. Another project might use a 256 × 192 painted creature with a flight-centre anchor.

For the workshop, the contract might specify a floor footprint, an entrance on the west wall, a shared origin for the shell and furniture, and a clear approach to the workbench.

Writing this down is how you avoid making the same decision slightly differently twenty times. The templates linked in the [README](../README.md) are planning worksheets. They do not configure the scripts automatically.

## 🎨 References have jobs

A reference for **style** tells you about materials, colours and rendering. A reference for **layout** tells you where things go. A reference for **identity** tells you which fox this is.

Use those roles deliberately. A compelling picture of a furnace doesn't become a door template because it happens to be nearby. A generated animation row still needs to be checked against the original character.

Prove one useful slice of the work first: the fox's idle and run, or the workshop shell with one registered bench. Once the contract works, expand the set. For a narrow repair, work directly on the failed part.

## 🧾 Keep the history that makes repairs cheap

Save the source image immediately. Keep the exact prompt if it was generated, reference roles, actual dimensions, a source hash, and revision notes. Record reused, mirrored and reversed frames honestly.

When the fox's jump needs another pass, you should be able to replace that source and rebuild its exports without asking the generator to reinvent the other animations. If the build shares a palette, account for the possibility that changing one source also changes the colours in other frames.

The source ledger tracks file revisions. The animation manifest tracks ordered frames and playback. They are separate records because they answer separate questions. [The tool guide](TOOLS.md) has examples of each.

## 🧰 Process with the right assumptions

**Cleanup:** the included cleaner follows pale neutral pixels connected to the image exterior. It can preserve a light control panel enclosed by a dark machine. It can also erase a pale sleeve connected to the background. That needs an authoring repair or a reviewed mask, not a larger confidence adjective.

**Registration:** keep a common origin across a room shell, furniture and effects. For a character, keep the intended anchor while allowing the body to crouch or rise. Independently centring every crop makes an animation wobble even when each individual frame looks tidy.

**Slicing:** uniform strips need explicit frame dimensions, offsets and spacing. The slicer can also write a single-state manifest that the validator and contact-sheet tool understand. It doesn't discover unevenly arranged poses or invent missing frames.

**Alpha polygons:** useful for examining the visible silhouette, with configurable filtering and simplification. Collision still depends on your game's design. A lamp's light halo and its solid base are very different objects to a walking fox.

## 👀 Review where the asset will live

Inspect a full-size view for edge defects and a game-size view for readability. Review animation playback and transition endpoints, not just stills. Check the workshop beside its neighbours and with a character approaching the bench.

The source audit sheet fits images into cells. Different source dimensions therefore appear at different scales. Use equal-canvas inputs or a separate in-game view when comparing actual size.

| Claim | Evidence |
|---|---|
| The source is unchanged | Its hash matches the ledger |
| The frames have the required dimensions | The validator passes |
| The fox remains the same character | Visual review against its reference |
| The run loops smoothly | Playback and endpoint review |
| The bench leaves a usable entrance | Geometry and in-game approach checks |
| The asset shipped correctly | Review of the relevant packaged build |

A successful script run is valuable. Let it answer the question it actually checked.

## 🎮 Fit the game you're making

There is no compulsory palette, room size, humanoid body, direction count or game engine. Pixel art may need integer scaling. Painted sprites may need soft alpha. A flying creature may have no foot pivot at all.

The toolkit carries production lessons across those projects. Native export formats, collision authoring, 3D modelling, rigging and engine-specific automation need tools suited to your project. The included engine references help an agent identify what to inspect; they aren't bundled exporters.

Run the [offline demo](GETTING_STARTED.md), then try one existing asset from your project. Define its contract, preserve its source, package it and review it at the scale your player will see. When that works, give the next asset the same treatment.

The fox can keep its boots. You can keep your afternoon. 🦊
