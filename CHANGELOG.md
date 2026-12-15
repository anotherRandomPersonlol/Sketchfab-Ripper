# Changelog

## Unreleased

### Fixed
- **Installs from a GitHub release link never updated.** A userscript manager checks the exact link that the script was installed from, so an install from the v1.7.0 release file kept checking the v1.7.0 file. The release file now has `@updateURL` and `@downloadURL` that point to the newest release. The files of the old releases were replaced with v1.7.7 plus these links, so those installs update once and then follow new releases. The file on main and the Greasy Fork version have no change.

### Changed
- **Less lag while a model loads on slow computers.** The script now does its texture work when the browser is idle, not while the viewer loads the model. Textures that the script downloads itself start one at a time, at low priority. Textures that the script reads back from the viewer are flipped and encoded to PNG or JPEG later, not in the viewer's render pass. The export runs any work that is still waiting before it builds the file, so the exported files have no change.
- The log line `patched <bundle>.js` now shows how long the bundle download took and its size. The page waits for this download, so the line shows if the download causes the delay.

### Added
- The two libraries that the script loads (JSZip, FileSaver) now have integrity hashes. If the file on the CDN changes, Tampermonkey does not load it, and Greasy Fork warns the author.
- Greasy Fork now shows the tested browsers (`@compatible`): Chrome with Tampermonkey and Firefox with Violentmonkey.
- Two GitHub workflows for issues. **Issue check**: a new bug report gets one comment that lists what is missing (the full `[Ripper]` log, the model link, a real title, the newest version, screenshots for problems you can see), and the comment updates when the reporter edits the issue. **Stale issues**: an issue with the label `awaiting response` closes after 14 + 7 days without an answer.

## v1.7.7

### Fixed
- **With the script on, the viewer showed some textures at a lower resolution** (issue #10, Goblins). The script chooses which image variant the viewer loads, and it picked by file size in bytes. Pixel-art originals (for example from Blockbench) are tiny files, so a 32x32 variant won. The script now picks by pixel size and never gives the viewer a smaller image than the one it asked for.
- **Pixel-art textures looked blurred in the export.** The viewer draws them with NEAREST filtering (sharp pixels), but the GLB had no texture sampler, so glTF viewers and Blender smoothed them. Textures with NEAREST filtering in the viewer now get a NEAREST sampler in the GLB.

### Changed
- README: the console errors that ad blockers cause (`Failed to fetch`, `ERR_BLOCKED_BY_CLIENT`) are harmless and not from the script.
- The script file now includes the MIT license text, the same as the `LICENSE` file. The notice stays with every copy of the script, also when it is installed or copied without the repository.

## v1.7.6

### Fixed
- **Stretched triangles between separate parts, and the same geometry repeated in several meshes** (issue #8, Arrow Type). The viewer can store several objects in one shared index buffer and draw each object with only a range of it. The script exported the whole buffer for every object, so each mesh held all the other objects too, plus the strip triangles across the range ends that the viewer never draws. The script now exports only the range that each object draws. Arrow Type: 9.3 MB GLB before, 2.3 MB after.

### Changed
- **Drop strip slivers** is off by default. The stripes it removed came from the whole shared index buffer (see above). The Treehouse model exports with no stripes with the setting off. The setting stays as a fallback. If you changed any setting before, your saved value stays as it is.
- The bug report form asks for the full `[Ripper]` log, from `init` to `export done`, with an example.

## v1.7.5

### Fixed
- **Viewer stuck on "Loading 3D model" when the userscript manager runs the script in a sandbox** (seen in Firefox). Some managers ignore the header's request to run in the page (`@inject-into page`, `@sandbox JavaScript`). The viewer code then cannot call the script's hooks ("Permission denied to access property") and no model loads. The script now checks this on the first viewer bundle: in a sandbox it leaves the viewer unpatched, so models load normally, and the panel says to use Violentmonkey or Tampermonkey.
- The check that the patched viewer code ran to the end no longer fails in a sandbox by itself (the page now creates the marker object).

### Added
- Export tests (`tests/`) and a Tests workflow on every push and pull request; the UI image in `docs/images/` is generated from the code.

## v1.7.4

### Added
- **Centre at origin** setting (off by default). Moves the whole model so its centre is at the origin and its lowest point at height 0. Many models sit far from the origin in Sketchfab's scene; for example the teeth model from issue #3 came out about 6.6 cm above the origin. For static models the move is baked into the vertex positions, so scene_root and the object pivots stay at the floor centre under the model. Skinned or animated models move by their top nodes instead. Works for GLB and FBX, and annotations move with the model.

## v1.7.3

### Added
- **Split into loose parts** setting (off by default). The viewer merges objects that share a material and cuts the result into pieces of at most 65,535 vertices, through the objects. With the setting on, the export joins the pieces again and writes one mesh per connected part, for example the 32 teeth of a dental model instead of 9 cut pieces. Vertices are joined only at exactly the same position, so objects that touch stay separate. Works for GLB and FBX.

### Fixed
- Textures that the viewer shows without a protection key were never captured, so they were missing from the export (issue #5: the arches and balcony people of the Oscars theater). The script captures textures when the viewer rebuilds an image, and the viewer only does that for images with a key. Images without a key are now downloaded directly, at the largest size without a key (often the original file). Images with a key stay on the old path.
- A material with additive opacity (the viewer adds its colour, so black is invisible) exported as a solid card with a black background (issue #5: the Oscar statue cards). glTF has no additive blending, so the brightness of the colour image now becomes its alpha, and the material blends.

## v1.7.2

### Added
- **Export annotations** setting (off by default). Each annotation becomes an empty object at its point on the model, named after its title, in an `annotations` group. The text and the camera view are kept as custom properties (glTF extras). Works for GLB and FBX.

### Fixed
- A model uploaded as one mesh with no name (for example a 3D scan) is exported. Before, the script skipped every mesh without a name, so such a model gave an empty export ("meshes: 0" while the model was on screen). Unnamed meshes outside the model, such as the viewer's annotation markers, are still skipped, and both cases are logged.
- A model with no texture files (for example one shown with the viewer's matcap) no longer waits for the texture timeout at export. The wait skipped nothing before, so it also counted the matcap and the generated colour atlas, which the export never uses. The wait message now names the channels that are still loading.
- A material shown with a matcap (and no colour texture) gets the matcap's colour as its base colour. Before, it exported with the unused base colour (often white), for example a pink matcap model came out white. glTF and FBX have no matcap, so this is the mean colour of the middle of the matcap sphere.
- On a small screen, the panel stays inside the window. The settings list scrolls, and the panel moves up when the settings open near the bottom edge. The panel title cannot be dragged out of the window.

## v1.7.1

### Fixed
- FBX: a see-through material whose opacity is a value (for example a rotor blur at 5%) stays see-through in Blender. The opacity is baked into the alpha of a copy of its colour image (`<image>_a5.png`), because Blender replaces the opacity value with the image alpha. The GLB is unchanged.
- **Drop strip slivers** no longer cuts holes where a strip triangle shares its long edge with the mesh's separate triangle list (thin holes, for example along a helicopter tail). The filter now counts edges over all triangle parts of the mesh. Such holes cannot be fixed in Blender with Fill: the filled face uses the wrong vertices and stretches across the texture.
- A triangle strip that jumps between two separate parts of a mesh (for example two rotor discs in one strip) no longer leaves a thin stripe between them when **Drop strip slivers** is on. Before, only bridges longer than 20 typical edges were checked.

## v1.7.0

### Fixed
- RECORD ALL CLIPS that ends with one recorded clip (for example, cancelled after the first clip) now exports that clip. Before, the export had no animation.
- After a language change, you can drag the panel again.
- A cancelled RECORD ALL CLIPS now shows "Recording cancelled". When the clip list cannot be read, it shows "Recording failed" instead of "Recorded 0 clips".
- Clip recording follows the viewer's playback speed (x0.1, x0.5, x2), also when you change the speed during a recording. Before, at x0.5 or x0.1 the recording ended too early. The exported clip always plays at normal speed, so a slow speed gives more frames per second of animation (with Record FPS set to Max).
- An export started in a background tab no longer stops at "Building scene" until you open the tab again.
- Untextured materials that use the viewer's Diffuse colour (specular/gloss workflow) keep their colour. Before, they were exported white (for example the lamps, cables and papers of the Abandoned Warehouse).
- If one metal, roughness or gloss image cannot be decoded, the other maps of that material are still merged.
- With **Vertex color sRGB>linear** off, FBX vertex colours are no longer converted to sRGB a second time (they were too bright). The GLB marks such colours with `asset.extras.vertexColorSpace: "srgb"`.

### Changed
- The console log reports viewer patches that did not apply, and an error when the patched viewer code did not run (for example, when the page blocks inline scripts). At export start, one line lists which viewer data was found. These lines help with bug reports after a Sketchfab update.
- The script header asks the userscript manager to run the script in the page (`@inject-into page`, `@sandbox JavaScript`). Greasemonkey 4 is not supported.
- An FBX export no longer builds the GLB file it does not use (less memory on large models).
- The console log shows more settings changes, and a warning when the settings cannot be saved (for example, in a private window).
- Code cleanup: unused code and duplicate helpers removed, outdated comments and notes corrected.

## v1.6.0

### New
- The panel is translated: English, Polish, Russian, Japanese, Korean, Spanish, Portuguese (Brazil), German, French and Simplified Chinese. It uses the language of your browser. The new **Language** setting changes it. The console log stays in English.
- Greasy Fork shows the script in the search of these languages (localized name and description).
- Issue form for translation problems.

### Fixed
- Export scale accepts a comma as the decimal separator (`0,01`). Before, some browsers did not accept `0,01` in the field.

### Changed
- The panel is wider while the settings are open, and progress texts wrap instead of being cut.

## v1.5.0

### New
- FBX export: click **FBX** under **Download**. The zip has a binary FBX 7.4 file and the `textures` folder. The file has the same scene as the GLB: nodes, meshes, materials and textures, the skeleton with its bind pose and skin weights, every recorded clip (one animation stack each), morph targets with their animated weights, and vertex colors. Tested by importing into Blender 5.2 and comparing every vertex with the GLB, in the rest pose and in every clip.
- Progress bars: one bar shows the stage (for example "3/6 Building scene" or "2/5 Recording Idle") and one bar shows the progress in that stage. The texture wait shows the captured textures, the merge stage shows the metal/rough and opacity maps done.

### Changed
- The panel has a new look. The download buttons are blue, the record buttons are red, and a button that cannot be used is grey.
- RECORD is now RECORD SINGLE CLIP. It is grey when the model has no animation clips.
- The download buttons are grey while a recording or an export runs.
- FBX export merges the metal/rough maps as PNG (no JPEG loss), because the FBX needs them split again. The FBX zip leaves out the packed metal/rough image, which the FBX does not use.

## v1.4.0

### Fixed
- Skinned models now export the real skeleton: bones with their names, their parents and a bind pose (inverse bind matrices). Before, every joint was a direct child of the skeleton root with an identity inverse bind matrix, so in Blender all bones sat at the root and a cleared pose (Alt+R, Alt+G, Alt+S) lost the shape ([#2](https://github.com/anotherRandomPersonlol/Sketchfab-Ripper/issues/2)).
- When the rig cannot be read, or a local bone matrix cannot be stored exactly, the skin uses the old flat joints. The console log shows which one was used and why.

## v1.3.2

### Changed
- The repository is now github.com/anotherRandomPersonlol/Sketchfab-Ripper. The home, support and icon links in the script header use the new address. The `@namespace` line stays the same, so Tampermonkey keeps treating it as the same script.

## v1.3.1

### Changed
- The script has an icon in Tampermonkey and on Greasy Fork: the Sketchfab logo (`docs/icon64.png`), used as described on the Sketchfab press page.
- README: the script is not an official Sketchfab tool.

## v1.3.0

### Changed
- The script uses modern JavaScript syntax: `let` and `const`, arrow functions, template literals. Exports are the same as in v1.2.1 (tested on 5 models: static, rigged with 26 clips, vertex colours and morph targets). `tools/migration/` has the converter and the checker that compares the new code with the old code.

## v1.2.1

### Fixed
- A joint that does not move in a clip, but is held away from the rest pose, now keeps that pose in the clip. Before, a glTF player showed the rest pose for that joint, so the clip looked wrong (for example Sit1 of "Simple rigged and animated character"). The same fix applies to moving meshes without a skin and to morph weights.

## v1.2.0

### New
- New setting: Keep still clips (off by default). A clip in which no joint moves (a pose clip) is exported as a pose of the skeleton, with two equal keys at the start and the end of the clip. With the setting off, such clips are left out of the file, as before.
- README: list of tested models.

## v1.1.4

### Changed
- The script header has a `@namespace` line (Greasy Fork needs it). Tampermonkey sees this as a new script, so a user who installed an older version can have two copies. Remove the old copy.

## v1.1.3

### Changed
- The script header has no fixed update address. Tampermonkey updates the script from the place that you installed it from (GitHub or Greasy Fork).

## v1.1.2

### New
- New setting: Reduce keyframes (on by default). Leaves out animation keys that the keys before and after them already give, within a small tolerance. Animated exports are about half as large. Turn it off if an animation looks wrong.

### Changed
- The zip file is compressed. Textures are stored as they are, because PNG and JPEG are already compressed.
- Every setting has a tooltip that tells what it does.
- The script header has `@license MIT`.

### Fixed
- The GLB no longer has an empty node for the skipped wireframe overlay.
- The GLB no longer has unused time data for clips that are not exported.

## v1.1.1

### Fixed
- The export no longer contains the wireframe overlay of the viewer as a second mesh. It looked like a stretched copy of the model made of lines, and it did not move with the animation.

### Changed
- The log names the clips that are not exported because they do not move.
- The script header uses `@match` and not a regular expression in `@include`. The script runs on the same pages as before.

## v1.1.0

### New
- Records one full loop of the active clip automatically when you click RECORD.
- Exports material values for models without textures: base color, metalness, roughness, emission and opacity.
- Exports alpha mask (cutout) materials and opacity images without a base color image.
- Follows the Single Sided setting of each material.
- Exports bones with non-uniform scale and shear without data loss, also in Blender.
- Keeps expression switches (bones scaled to zero) instant, as in the viewer.
- New settings: Record FPS, Export scale, Auto single sided, Drop strip slivers, Vertex color sRGB>linear, Flat metal/rough from viewer.
- Issue forms for bug reports and feature requests.

### Fixed
- The viewer bundle ran many times, which used all WebGL contexts and a very large amount of memory.
- Large models lost geometry because separate chunks were merged as duplicates.
- Long thin "stripes" between separate parts of strip geometry.
- Missing triangles in meshes with more than one primitive.
- Textures from a different material, unused textures and duplicate merged textures in the zip.
- Texture file names with spaces or special characters broke the links in the GLB.
- Zero and mirrored bone scales were exported wrong.
- Many smaller problems that two code reviews found (index limits, export during recording, settings validation, memory use).

### Changed
- Script name is now "Sketchfab Ripper", version 1.1.0. The file is now `src/Sketchfab-ripper.user.js`, so Tampermonkey can install it from a link and update it.
- Quieter console log. Each export still lists the materials, so you can paste the log in a bug report.

## v1.0.0
- Multi-clip recording (RECORD ALL CLIPS).
