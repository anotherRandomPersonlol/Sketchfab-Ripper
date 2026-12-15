# Sketchfab Ripper

[![Greasy Fork installs](https://img.shields.io/greasyfork/dt/600578?label=Greasy%20Fork%20installs&color=670000)](https://greasyfork.org/en/scripts/600578-sketchfab-ripper)
[![Greasy Fork version](https://img.shields.io/greasyfork/v/600578?label=version)](https://greasyfork.org/en/scripts/600578-sketchfab-ripper)
[![Greasy Fork rating](https://img.shields.io/greasyfork/rating-count/600578?label=rating)](https://greasyfork.org/en/scripts/600578-sketchfab-ripper/feedback)
[![GitHub release downloads](https://img.shields.io/github/downloads/anotherRandomPersonlol/Sketchfab-Ripper/total?label=GitHub%20release%20downloads)](https://github.com/anotherRandomPersonlol/Sketchfab-Ripper/releases)
[![License: MIT](https://img.shields.io/github/license/anotherRandomPersonlol/Sketchfab-Ripper)](LICENSE)

![Sketchfab Ripper: four exported models rendered in Blender](docs/social-preview.png)

> **For personal archival and educational use only.**
> Respect the copyright of the model creators and the Sketchfab terms of service.
> Do not use this tool to share models that you do not have the rights to.

Sketchfab Ripper is a userscript for Tampermonkey. It exports the model that the Sketchfab viewer shows as a GLB or FBX file, with the skeleton, the animation and the textures.

## Features

- GLB export
- FBX export (binary FBX 7.4)
- Features in export: skeleton, skinning, bones, animation, morph targets/shapekeys, vertex colors, materials. More below
- Animation recording: Single clip or all clips
- Animation of unskinned parts and of morph target weights
- PBR textures
- Material values for models without textures
- Vertex colors, multiple primitives in one mesh, triangle strips and fans.
- Single-sided and double-sided materials
- Bones with non-uniform scale and shear
- Progress bars for recording and export, Current stage and the progress
- The panel in English, Polish, Russian, Japanese, Korean, Spanish, Portuguese (Brazil), German, French and Simplified Chinese. If a text is wrong in your language, [report it](https://github.com/anotherRandomPersonlol/Sketchfab-Ripper/issues/new?template=translation.yml).
- A settings panel (gear icon)

## Requirements

- A browser, for example Chrome, Brave, Edge or Firefox.
- [Tampermonkey](https://www.tampermonkey.net/) or a compatible userscript manager.

Tested with Tampermonkey (Chrome) and Violentmonkey (Firefox). The script must run in the page itself, not in an isolated sandbox. Greasemonkey 4 runs scripts only in a sandbox, so the script does not work with it. In Chrome and other Chromium browsers, turn on **Allow User Scripts** for Tampermonkey (Extensions > Tampermonkey > Details). Panel won't show if its not on

## Install

1. Install Tampermonkey in your browser.
2. Open one of these links:
   - [Greasy Fork](https://greasyfork.org/en/scripts/600578-sketchfab-ripper)
   - [GitHub (Sketchfab-ripper.user.js)](https://raw.githubusercontent.com/anotherRandomPersonlol/Sketchfab-Ripper/main/src/Sketchfab-ripper.user.js)
3. In the Tampermonkey page that opens, click **Install**.

Install from one place only. If you have the script from both, remove one copy.

Tampermonkey updates the script from the place that you installed it from.

If the install page does not open:

1. Open [`src/Sketchfab-ripper.user.js`](src/Sketchfab-ripper.user.js) and copy all the text.
2. In Tampermonkey, click **Create a new script**.
3. Delete the template text and paste the script.
4. Save the script.

## Export a model

1. Open a model page on Sketchfab.
2. Wait until the model is fully visible and the **MODEL RIPPER** panel shows (in viewer to the right).
3. If the model has animation, do one of these steps:
   - To record the selected clip, click **RECORD SINGLE CLIP**. The script records one full loop and stops.
   - To record all clips, click **RECORD ALL CLIPS**.
4. Wait until the recording stops. The progress bars show how far it is.
5. Under **Download**, click **GLB** or **FBX**.

The download is a zip file. It contains the GLB or FBX file and a `textures` folder.

The record buttons are grey when the model has no animation clips (RECORD ALL CLIPS needs two or more). The download buttons are grey while a recording or an export runs.

If you do not record, the export contains the model in its current pose.

> Keep the Sketchfab tab visible while you record. The browser pauses a hidden or minimized tab, and the recording then loses frames.

## Settings

Click the gear icon in the panel. Settings are saved between visits. Hover over a setting name to see what it does.

![The panel before and after the UI update: separate GLB and FBX buttons, grouped sections, a scrollable settings list](docs/images/ui-update.png)

| Setting | Default | What it does |
|---|---|---|
| Language | Auto | Language of the panel. Auto uses the language of your browser. |
| Max seconds | 12 | Stops a manual recording after this time. |
| Record FPS | Max | Frames per second in the recording. Lower values make smaller files. |
| Auto-reload | On | Reloads the page one time if the script cannot connect to the viewer. |
| Double sided | On | Marks materials as double-sided, as in the viewer. |
| Auto single sided (viewer flag) | On | Keeps a material single-sided if the viewer shows it single-sided. |
| Drop strip slivers (stripes) | Off | Removes long thin triangles that connect separate parts. The draw-range fix in v1.7.6 removed the cause of these stripes, so this setting is a fallback for a model that still shows them. |
| Reduce keyframes | On | Leaves out animation keys that interpolation between the neighboring keys already reproduces. Files get about half as large. Turn it off if an animation looks wrong. |
| Keep still clips | Off | A clip in which no joint moves (a pose clip) becomes a pose of the skeleton, with two equal keys. Off: such clips are left out of the file. |
| Export annotations | Off | Each annotation of the model becomes an empty object at its point, named after its title ("1. Title", in an `annotations` group). Its text and camera view (`eye`, `target`) are kept in the node's extras (custom properties in Blender). |
| Split into loose parts | Off | The viewer merges objects that share a material and cuts them into pieces of at most 65,535 vertices, so one object can be spread over two meshes. On: the pieces are joined again, and every connected part becomes its own object (for example each tooth of a dental model). Animated meshes and meshes with shape keys are left as they are. Original object names are not in the viewer, so the parts are named `mesh_0_part_01`, `mesh_0_part_02`, and so on. |
| Centre at origin | Off | Many models sit far from the origin in Sketchfab's scene (the viewer frames the camera on them). On: the model is moved so the centre of its bounding box is at X = Z = 0 and its lowest point at Y = 0, after the export scale. For static models the object pivots stay at the origin, under the model. Annotations move with it. |
| Vertex color sRGB>linear | On | Converts vertex colors to the color space that glTF uses. |
| Flat metal/rough from viewer | On | Uses the metalness and roughness values of the viewer for materials without textures. |
| Export scale | 1 | Multiplies the size of the model. Use 0.01 for a model in centimeters. |
| MR format | JPEG | File format of the merged metallic-roughness textures: JPEG (small) or PNG (lossless). |
| Rest pose | Clip 1st frame | Sets the rest pose of the skeleton: the first recorded frame or the Static Pose of the viewer. |

## Open the export

- **glTF viewer**: drop the GLB file on [gltf-viewer.donmccurdy.com](https://gltf-viewer.donmccurdy.com/). This viewer shows the export exactly.
- **Blender**: use **File > Import > glTF 2.0** with the default options.
- **Validator**: drop the GLB file on the [glTF validator](https://github.khronos.org/glTF-Validator/) to check it.
- **FBX in Blender**: use **File > Import > FBX** with the default options. Each clip becomes an action (Dope Sheet > Action Editor). Keep the `textures` folder next to the FBX file.

### FBX notes

- The FBX file uses Y up and meters, the same as the GLB.
- FBX has no packed metal/roughness texture. The zip has a separate roughness map and metallic map (`*_roughness.png`, `*_metallic.png`). The roughness map is in the Shininess Exponent slot, which Blender reads as roughness. Other apps can read that slot as glossiness: if a material is too shiny, invert that map.
- Blender shows transparent materials in Dithered mode after an FBX import. The GLB import uses Blended mode.

## Tested models

I exported these models with the script and opened them in Blender. The list grows as the script improves. The [Credits](#credits) section has the authors and the license.

- [phoenix bird](https://sketchfab.com/3d-models/phoenix-bird-844ba0cf144a413ea92c779f18912042)
- [Just a girl](https://sketchfab.com/3d-models/just-a-girl-b2359160a4f54e76b5ae427a55d9594d)
- [Shiba](https://sketchfab.com/3d-models/shiba-faef9fe5ace445e7b2989d1c1ece361c)
- [FREE 1975 Porsche 911 (930) Turbo](https://sketchfab.com/3d-models/free-1975-porsche-911-930-turbo-8568d9d14a994b9cae59499f0dbed21e)
- [Simple rigged and animated character](https://sketchfab.com/3d-models/simple-rigged-and-animated-character-18ba27a4a60b4b70be6d80234ae62413)
- [Goblins](https://sketchfab.com/3d-models/goblins-0e760d904ea3423da28ec3249edb269a) (pixel-art textures)
- [Treehouse: Noob vs Pro vs God](https://sketchfab.com/3d-models/treehouse-noob-vs-pro-vs-god-49958dc685494402b7b9bb935c6c916f) (triangle strips)
- [stl_binary](https://sketchfab.com/3d-models/stl-binary-cbe57ca94eea45b8926e4ee9f32bf2e2) (a binary STL upload)

These models came from bug reports. Each issue has the problem and the fix:

- [Goblins](https://sketchfab.com/3d-models/goblins-0e760d904ea3423da28ec3249edb269a): low-resolution and blurred textures ([#10](../../issues/10))
- [Arrow Type](https://sketchfab.com/3d-models/arrow-type-8052b51af4314da095789a617ac7416c): broken shape from a shared index buffer ([#8](../../issues/8))
- [SciFi Bow](https://sketchfab.com/3d-models/scifi-bow-39828f01fc6344ef94e2b0435d0f882a): no preview and no download ([#7](../../issues/7))
- [Oscars academy (Dolby Theater)](https://sketchfab.com/3d-models/oscars-academy-dolby-theater-67b572fd8f7044aab9da6bf765c5e0d6): missing textures ([#5](../../issues/5))
- [Shadowfrost Axe](https://sketchfab.com/3d-models/weaponcraft-assignment-shadowfrost-axe-dae-818c45484a9d49f7b0aa3c9da2070ddc): panel did not appear ([#4](../../issues/4))
- [Simple rigged and animated character](https://sketchfab.com/3d-models/simple-rigged-and-animated-character-18ba27a4a60b4b70be6d80234ae62413): bones not parented in Blender ([#2](../../issues/2))

A model that fails? Please [report it](#report-a-problem).

## Known limitations

- Most textures are downloaded directly. Protected textures are captured only when the viewer draws them, and the export waits up to 12 seconds for textures that are still loading. Wait until the model is fully visible before you export.
- The export has no tangents. Viewers calculate them from the normal map.
- If the panel does not show, reload the page.

## Report a problem

If a model does not export correctly, [open an issue](../../issues/new/choose) and use the bug report form. It asks for the model link, your settings, the steps and the console log. I need these to find the problem.

Lines such as `TypeError: Failed to fetch` or `ERR_BLOCKED_BY_CLIENT` come from Sketchfab requests that an ad blocker stopped. These lines are harmless, and the script does not cause them. The `[Ripper]` lines are the lines that help.

For questions, use [Discussions](../../discussions). For code changes, see [CONTRIBUTING.md](CONTRIBUTING.md).

Technical notes are in [`docs/NOTES.md`](docs/NOTES.md): how the viewer stores data, the decisions in the exporter and the test history. [`tools/`](tools/) has read-only console probes. Paste one in the console of the viewer frame to examine a model.

## Credits

- Original script injection: Risk
- Skeleton, animation and export work: anotherRandomPersonlol

Models in the social preview image. All four models use the [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) license. The image was rendered in Blender, with new lighting, a new background and text added.

- [phoenix bird](https://sketchfab.com/3d-models/phoenix-bird-844ba0cf144a413ea92c779f18912042) by [NORBERTO-3D](https://sketchfab.com/norberto3d)
- [Just a girl](https://sketchfab.com/3d-models/just-a-girl-b2359160a4f54e76b5ae427a55d9594d) by [腱鞘炎の人](https://sketchfab.com/Kensyouen)
- [Shiba](https://sketchfab.com/3d-models/shiba-faef9fe5ace445e7b2989d1c1ece361c) by [zixisun02](https://sketchfab.com/zixisun51)
- [FREE 1975 Porsche 911 (930) Turbo](https://sketchfab.com/3d-models/free-1975-porsche-911-930-turbo-8568d9d14a994b9cae59499f0dbed21e) by [Lionsharp Studios](https://sketchfab.com/lionsharp)

Models not in the social preview image but used in the README.md:
- [Simple rigged and animated character](https://sketchfab.com/3d-models/simple-rigged-and-animated-character-18ba27a4a60b4b70be6d80234ae62413) by [Christian Camelo](https://sketchfab.com/christiances)

## Disclaimer

Sketchfab Ripper is **not an official Sketchfab tool**. It is not made, endorsed or supported by Sketchfab. For official downloads, use the Download button on [sketchfab.com](https://sketchfab.com). The script icon is the Sketchfab logo, used as described on the [Sketchfab press page](https://sketchfab.com/press).

This tool is for **personal archival and educational use**. You are responsible for obeying:

- the copyright of the model creators,
- the [Sketchfab Terms of Service](https://sketchfab.com/terms),
- the laws of your country about digital content.

The author does not support the sharing of copyrighted content.

## License

MIT. See [LICENSE](LICENSE).
