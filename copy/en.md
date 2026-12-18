# AltRaw website copy: English

Review notes:

- `- key: text` is one string. Do not change the key on the left.
- In the feature list, `### id: Title` starts a section.
- `(0.3.8)` after a term marks a row that is new in 0.3.8.
- `[text](url)` is a link. `{version}` is replaced with the current version.

Feature sections use @shot for localized screenshots, @media for a layout and file-caption pairs, and @note for sources.

## Site

- site.name: AltRaw
- nav.features: Features
- nav.docs: Documentation
- nav.source: GitHub
- nav.home: Home
- nav.language: 中文
- nav.download: Download
- nav.skip: Skip to content
- nav.label: Main
- footer.label: Site
- footer.issues: Report a problem
- footer.license: License
- footer.copyright: © 2026 AltRaw
- footer.credits: Photo credits

- notfound.title: Page not found
- notfound.text: This page does not exist or has moved.

## Home page

- home.meta.title: AltRaw: modern RAW editor for Windows, macOS, and Linux
- home.meta.description: AltRaw is a free, open-source RAW editor and photo library for Windows, Apple Silicon Mac, and Linux. Download the installer, read the documentation, or view the source code.
- home.tagline: Modern RAW editor
- home.release: Version {version}, released on 18 December 2026.
- home.release.notes: Release notes
- home.download.windows: Download for Windows
- home.download.windows.note: Windows 10 or 11, x64, Vulkan 1.3
- home.download.mac: Download for macOS
- home.download.mac.note: Apple Silicon, macOS 13.3 or later
- home.download.linux: Download for Linux
- home.download.linux.note: x86_64 AppImage, experimental
- home.checksums: SHA-256 checksums
- home.all: All downloads
- home.warning: Back up every project file (.alcd) before you update. 0.3.9 saves a project in a new compressed format, and 0.3.8 or an earlier version may not open that project. Photos with Clarity, Sharpen, a Radial Mask, or a Linear Gradient Mask from 0.3.8 can look different in 0.3.9.
- home.warning.link: Before you update
- home.older: Older versions
- home.features: Feature list
- home.cli: alcedo-cli command reference
- home.screenshot.alt: The AltRaw editor with the Chinese interface, a photo of sheep on a grassland, the Navigator and Vectorscope cards on the left, and the Tone and Tone Curve panels on the right

## Download page

- download.meta.title: Download AltRaw for Windows, macOS, and Linux
- download.meta.description: Download AltRaw {version} for Windows, Apple Silicon Mac, and Linux.
- download.title: Download
- download.stable.title: AltRaw {version} Stable
- download.stable.windows: Windows
- download.stable.windows.note: Windows 10 or 11, x64, .exe installer
- download.windows.official: Official
- download.windows.official.note: {version}, build 3018
- download.windows.hotfix: AMD GPU Hotfix
- download.windows.hotfix.note: 0.3.8, build 3017
- download.stable.mac: macOS
- download.stable.mac.note: Apple Silicon, macOS 13.3 or later, .dmg
- download.stable.linux: Linux
- download.stable.linux.note: x86_64 AppImage, experimental
- download.stable.notes.title: Before you update
- download.stable.note.backup: Back up every project file (.alcd) first, for example to another disk. 0.3.9 saves a project in a new compressed format, and 0.3.8 or an earlier version may not open that project.
- download.stable.note.look: Photos with Clarity, Sharpen, a Radial Mask, or a Linear Gradient Mask from 0.3.8 can look different in 0.3.9. Photos edited in 0.3.7 or earlier look different, because ALDRT replaces OpenDRT and LMMSE replaces the RCD demosaic. If your finished work has to keep its look, export it from the earlier version first.
- download.stable.note.vulkan: The GPU and its driver must support Vulkan 1.3. Update the GPU driver first. AMD GPUs must be of the GCN architecture or later. If 0.3.8 did not start on your AMD GPU or showed a wrong image, use 0.3.9. For a GPU without Vulkan 1.3, use the [0.3.8 Preview]({legacy}), the last version with CUDA, OpenCL, and Metal.
- download.stable.note.linux: Linux: Vulkan 1.3, Wayland or X11, and glibc 2.35 or later. On Ubuntu, install libvulkan1 and libopengl0. Make the file executable with `chmod +x` before you start it. AI features are not available yet, and the in-app update does not cover the AppImage.
- download.stable.note.report: If you find a problem, [report it on GitHub]({issues}) with the files of the log folder (Settings > About opens it).
- download.checksums: SHA-256 checksums
- download.notes: Release notes
- download.older: Older versions are on [GitHub Releases]({releases}).

## Features page

- features.meta.title: Features of AltRaw {version}
- features.meta.description: All features of AltRaw {version}: RAW decoding, AI Denoise, DCP camera profiles, scene-referred color with the ALDRT display transform, node-based grading, Inspect cards and the color probe, AI Masks, Film Print spectral film simulation, LUTs, the Vulkan render engine, the photo library with mounted folders and Project Maintenance, search, versions and edit presets, export, and alcedo-cli.
- features.title: Features
- features.summary: All features of AltRaw {version}, by area.
- features.contents: Contents

- features.cameras: Supported cameras
- features.formats: RAW formats

### raw: RAW processing

@shot The RAW Decode page of the Develop node: camera profile, white balance, and lens calibration with the detected lens, next to a photo of water lilies
- **RAW decoding**: Open Bayer and Fujifilm X-Trans RAW files, DNGs from phones and drones, and high-efficiency NEFs from the Nikon Z 8, Z 9, Z 6 III and Z 50 II.
- **Demosaicing**: Use LMMSE or Neural for Bayer files and Neural or Legacy for X-Trans. At actual size, compare the colors along twig edges and the texture of the leaves.
@media dm | dm-branch-lmmse.png | LMMSE | dm-branch-net.png | Neural
- **Highlight reconstruction**: Estimate missing color from the channels that still hold detail in bright clouds, reflections and lights. Detail lost in every channel cannot be recovered.
- **White balance**: Start with the as-shot white balance or sample a neutral area. Fine-tune temperature and tint, then adjust warmth locally in a grading node.
- **Camera color and DCP**: Use embedded DNG color tables or choose a matching profile from a folder of DCP files. Edit the profile’s tone curve in the curve panel.
- **Lens corrections**: Match a lens profile to correct distortion, lateral chromatic aberration and vignetting.
- **Crop and rotate**: Set the aspect ratio and drag outside the crop to rotate. Use the grid to level the horizon.

### denoise: AI denoising

@media led | lab-led-in.jpg | Input | lab-led-public.jpg | RawNIND | lab-led-altraw.jpg | AltRaw
@note Panasonic S5 II, ISO 4000 [Denoising study](https://github.com/zidage/alcedo-denoise-lab)
- **Joint denoising and demosaicing**: For high ISO Bayer RAW files or deep shadows that need lifting, reduce noise during demosaicing. Compare the continuity of the light strips and the colored noise in the shadows above.
- **Batch processing**: Copy RAW settings to a batch. Inspect noise reduction in the editor or exported files. Library thumbnails use standard demosaicing.
- **Availability**: Download the model in Settings > AI Models on Windows or Apple silicon Macs. Linux and X-Trans are unsupported.

### tools: Tone and color

@shot The Tone Curve and the Whites and Blacks sliders of a Color Grade node, next to a photo of water lilies
- **Exposure and tonal range**: Adjust exposure in stops. Control shadows, highlights, blacks and whites separately to open up shadows while retaining deep blacks.
- **Tone curves**: Edit the combined curve or individual red, green and blue channels over a histogram. Read input and output in stops relative to middle gray. Presets include Linear, Classic Digital, Kodak 2383 and Velvia 50.
- **Selective color**: Sample a color with the HSL picker and adjust hue, saturation and lightness across eight color bands. Use saturation and vibrance for the whole image.
- **Color wheels**: Grade shadows, midtones and highlights with Lift, Gamma and Gain. Use Offset for an overall shift.
- **Detail and defaults**: Adjust clarity and sharpening separately. Set defaults for exposure, saturation, curves and lens corrections on newly imported RAW files.

### nodes: Node-based grading

@shot The Nodes panel with Develop, five Color Grade nodes with their masks, and DRT, next to a photo of a canyon at sunset
- **Grading nodes**: Add grading nodes between Develop and Display Transform. Keep base contrast, skin tones and background color separate, each with its own curves, wheels, LUTs and masks.
- **Layers and mask groups**: Connect, name and reorder nodes, or inspect the same adjustments and mask thumbnails as layers. Hide a layer to compare its effect or lock it against deletion.

### masks: AI and parametric masks

@media cliff | cliff_t_subject.jpg | Subject | cliff_t_background.jpg | Background | cliff_t_sky.jpg | Sky
- **AI masks**: Select the subject, background, sky or people. Add or remove individuals in a group photo. For other objects, click, draw a box or trace a path.
- **Refining a selection**: Add to or subtract from a selection and adjust expansion and feathering. Undo individual steps before confirming. Saved AI masks belong to the photo and are skipped when copying edits.
@media range | range-view.webp | Gradient with a luminance range
- **Parametric masks**: Draw a linear gradient and set its angle and transition width. Position, rotate and resize a radial mask with separate inner and outer feathering. Invert either mask or change its opacity.
- **Luminance range**: Narrow an existing selection by brightness and soften its boundaries. Within a sky gradient, select bright clouds and leave the darker ridge untouched.
- **Hue range**: Restrict a mask by hue and raise the saturation threshold to exclude near-neutral walls and clouds. Apply range controls to gradients, radial masks and saved AI masks.
- **Models and licensing**: Download models for AI masks. Linux is unsupported. Check the sky model terms before commercial use because the training data license is unclear.

### inspect: Scopes and sampling

@media inspect | probe-window.jpg | Samples on the cheek, flower and forehead (Ryan Breitkreutz, Signature Edits)
- **Scopes**: Place up to three tools beside the photo. Check exposure with a histogram, brightness across the frame with a waveform, channels with an RGB parade, and hue and saturation with a vectorscope.
- **Pinned samples**: Press P to pin up to four samples. Points 1, 2 and 3 mark the cheek, flower and forehead. Track the RGB values of the skin and petals alongside their positions on the vectorscope and tone curve.
- **A/B comparison**: Compare the original and current edit or two versions, side by side or with a split. Zoom to actual pixels and choose which side to sample.

### color: Color management and HDR

@media plot | ap1.svg | [CIE 1931](https://doi.org/10.25039/CIE.DS.xvudnb9b) standard observer. ACEScc uses AP1 primaries. The other triangles show output gamuts.
- **Grading space**: Grade in ACEScc with AP1 primaries and 32-bit floating-point precision. Switch between ALDRT and ACES 2.0 after grading without changing the nodes or masks.
- **Gamut and display profiles**: With ALDRT or ACES 2.0, choose Rec.709, P3-D65 or Rec.2020 separately from the transfer function and peak brightness. Preview with per-display ICC profiles on Windows.
- **HDR preview and output**: Choose PQ or HLG. Preview HDR on a Mac with an HDR display and export Ultra HDR JPEG for sharing.

### aldrt: ALDRT display transform

@media tower | aldrt-3w.jpg | ALDRT | aces-3w.jpg | ACES 2.0
@note Same grade with different display transforms. Tokyo Tower, [Duecki1](https://discuss.pixls.us/t/zojo-ji-and-the-tokyo-tower/61159) [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **Highlight color**: ALDRT is the default display transform in AltRaw. Its highlight rendering draws on Kodak 5207 printed on 2383. As exposure rises, pale colors approach white first while saturated colors retain their color longer.
@media sweep | sweep-clip.png | Clipping | sweep-aldrt.png | ALDRT
@note Hue varies across each row. Exposure increases from −3 EV at the bottom to +5 EV at the top.
- **Highlight roll-off**: Clipping individual channels can leave abrupt bands of color in bright areas. Adjust highlight roll-off to control how quickly colors fade to white, and hue flow to shape the shifts along the way.
@media plot | aldrt-en.svg | [ALDRT](https://github.com/zidage/alcedo_display_transform) neutral tone scale, SDR peak 100 cd/m², contrast 1.2.
- **Tone mapping**: Each stop doubles scene brightness. The curve flattens toward the display peak to fit a wider range of highlights on screen. Set middle gray and contrast to adjust the brightness and separation of midtones.
- **Color controls**: Adjust purity for color intensity and dye coupling for how strongly it varies with brightness. Gamut hue flow controls shifts near the target gamut boundary.

### film: Film simulation

@shot Film Print with the negative film browser open and Kodak Portra 800 selected, over a photo of Victoria Harbour at night
- **Negatives and prints**: Pair 30 color negatives from Kodak, Fujifilm and Agfa with 18 photographic papers and cinema print stocks. Changing the print material alters shadow tones and color even with the same negative.
- **Negative scanning**: The digital files you get back from a film lab usually come from a scan. A scanner reads the negative, and the image is inverted and color corrected. Choose Negative Scan for that look, without simulating a paper or cinema print.
@media prints | mx_portra400_2383.webp | Kodak Vision 2383 | mx_portra400_endura.webp | Kodak Endura Premier | mx_portra400_scan.webp | Negative Scan
@note Kodak Portra 400, photo by jeremyrh [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **Scan output**: Start with automatic color correction or adjust scan exposure, contrast, black level and color balance. Scans support SDR and HDR through ALDRT. Prints use Rec.709 SDR.
- **Slide film**: View Velvia 50, Velvia 100, Provia 100F, Astia 100F and Ektachrome E100 on a simulated light table.
- **Film grain**: Set grain strength from 0% to 200% under Style. Use 100% for the selected stock’s reference grain or 0% to turn it off. Choose a 16 mm, 35 mm or 70 mm format.

### luts: LUTs

- **Custom LUTs**: Add your own 3D .cube files to the user LUT folder, keeping existing subfolders. Apply a LUT in a grading node and use a mask to limit it to part of the photo.
- **Downloadable LUT packs**: Download Spectral Film LUT and spektrafilm in Settings > LUT for a total of 113 film LUTs.
- **Color space conversion**: Select the input and output encodings specified by the LUT author. Conversion is automatic from there. For a LogC4 to sRGB LUT, choose those two settings without first exporting a Log image.
- **Encoding settings**: Choose from ACES, ARRI LogC, Canon Log, F-Log, V-Log, N-Log, Apple Log, sRGB, PQ, HLG and more. Save settings per LUT and copy them with the grade.
@shot The LUT browser in grid view, with a preview of each LUT on an aerial photo of a pool
- **LUT browser**: Preview looks side by side on the current photo. Filter by source, brand or print stock, then set strength from 0% to 100%.

### effects: Grain, diffusion and halation

- **Grain with any grade**: Add grain to your own grade under Post-processing > Texture without selecting a film simulation or a LUT. Choose a format for grain size and set strength from 0% to 200% for visibility.
@media forest | expose_forest.webp | Forest light, Kodak Vision3 250D / Duraflex Plus, photo by bestman8 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **Diffusion**: Soften bright light sources while preserving texture in the midtones. Adjust strength to control the glow around lights.
- **Halation**: Add a reddish halo along high-contrast edges, particularly around illuminated signs and reflections at night.
@media soft | hal_soft.webp | Diffusion 60, halation 1 | hal_red.webp | Diffusion 0, halation 8
@note Kodak Vision3 500T / Vision 2383, Signature Edits se034

### history: Versions and batch editing

@shot Compare view with a divider between the unadjusted photo and the current state
- **Edit history**: Branch from any step, name each version and compare edits. Reopen the project to continue undoing earlier changes.
- **Editing presets**: Drag a version into Presets to save it. Drag a preset back to create a new version, apply it to multiple photos or share an .alcpreset file.
- **Selective copy and paste**: Copy a complete look, selected nodes or individual settings. Apply the same white balance to a series without changing each crop.

### library: Library and culling

@shot The Library with color labels, Delete marks, and the By Custom Label filter in the inspector
- **RAW import**: Drag photos and folders from a card or drive into a collection. For RAW + JPEG shoots, import just the RAW files and skip duplicates.
- **Mounted folders**: Keep collections in sync with folders on disk. Move photos within the mounted area without losing edits. Browse folders by drive and relink them after a drive change.
- **Combined filters**: Combine date, camera, lens, rating and custom tag filters. Find four-star photos shot with a particular lens on a given day, then sort by edit time and group by camera.
- **Culling and labels**: Browse in adaptive rows or a classic grid. Cull with color labels, ratings and rejection flags. After filtering, batch ratings and pasted edits apply only to visible selected photos.
- **Project maintenance**: Relink folders on offline drives and inspect duplicate records, missing photos and changed originals. Clean up project records without deleting source files.
- **Non-RAW input**: Import JPEG, PNG, TIFF and OpenEXR images with embedded color profiles or choose a color space in the input panel.

### search: Search and AI tags

@shot The search palette with commands, camera filters, and photo previews
- **Metadata search**: Combine date, camera, lens, focal length, ISO, aperture, shutter speed and rating. Enter iso800 for ISO 800 only and preview matches in the search window.
- **Natural language search**: Describe a scene such as “sunset by the sea.” Download the multilingual model for image search and automatic tagging. Metadata search is available on Linux.

### export: Export

@shot The Export tab of the Library: preset, destination, file naming, and metadata
- **File formats**: Export JPEG, Ultra HDR JPEG, 8- or 16-bit PNG, 8-, 16- or 32-bit TIFF and 16- or 32-bit floating-point OpenEXR.
- **Size and presets**: Size by long edge, bounding box or print dimensions and DPI. Save settings for web, social media, printing or archiving.
- **Naming and privacy**: Build filenames from dates, cameras, lenses, ratings and sequence numbers. Choose whether to include EXIF, ICC and GPS data. Camera and lens serial numbers and edit history are omitted.
- **Export queue**: Keep missing files in the queue while exporting the rest of the batch.

### engine: GPU preview

- **Interactive preview**: Preview edits as you drag a slider. Release it for full quality and zoom to actual pixels to check focus, noise and sharpening.
- **GPU requirements**: Windows, Apple silicon Macs and Linux require Vulkan 1.3. The experimental Linux build does not support AI features.

### cli: CLI and automation

- **alcedo-cli**: Use scripts to open projects, import, search, rate, render previews and export batches. Run alcedo-cli schema for parameters and return values.
- **Agent editing**: Run an agent in a background session or let it control the open editor. Zoom, pan and inspect scopes during a session. Stop control and review or undo changes in history.

### models: AI models

- **Downloads**: Check file sizes, licenses and download progress in Settings > AI Models. AI features are unavailable on Linux.

### app: Application


- **Languages**: English and Simplified Chinese.
- **Welcome screen**: The most recent project shows as a preview, with a cover of its first photos, the photo count, the count of edited photos, and the capture date range.
- **Background tasks**: A status lamp in the top toolbar opens to show a running task or an error. Click the lamp to open or close it.
- **Side panels** (0.3.8): Drag the edge of a side panel of the editor to change its width, or drag past the minimum to fold the panel.
- **Errors** (0.3.8): Errors show in one notice with the cause and details that you can copy: render errors, failed photos on their export queue rows, import and save failures, and AI Mask, AI label, LUT, AI model, and mounted folder errors.
- **Logs**: Settings > About opens the log folder. Old log sessions are removed.

### requirements: System requirements

AltRaw runs on 64-bit Windows, on Macs with Apple Silicon, and on x86_64 Linux, with Vulkan 1.3.

- **Windows**: Windows 10 or 11, x64, with a GPU and driver that support Vulkan 1.3.
- **macOS**: macOS 13.3 or later on Apple Silicon (M1 or later). Vulkan runs through MoltenVK, which is included in the app.
- **Linux** (0.3.8): Experimental. x86_64 with a Vulkan 1.3 driver, in a Wayland or X11 session. The AppImage is built on Ubuntu 22.04 and starts on distributions with glibc 2.35 or later. It needs the Vulkan loader and libOpenGL of the distribution (on Ubuntu: libvulkan1 and libopengl0). So far it has run on a software Vulkan driver only. The in-app update covers Windows and macOS: on Linux, download the new AppImage from the release page.
- **GPUs without Vulkan 1.3**: Use the [0.3.8 Preview](https://github.com/zidage/AltRaw/releases/tag/v0.3.8-preview), the last version with CUDA, OpenCL, and Metal.
- **Memory**: 8 GB at least. 16 GB or more for large libraries.
- **Downloads in the app**: AI models and film LUTs are separate downloads in Settings.
- **Upgrading from 0.3.8**: Back up every project file (.alcd) before you update. 0.3.9 saves a project in a new compressed format, and 0.3.8 or an earlier version may not open that project. Photos with Clarity, Sharpen, a Radial Mask, or a Linear Gradient Mask from 0.3.8 can look different in 0.3.9.
- **Upgrading from 0.3.7 or earlier**: Back up every project file (.alcd) before you update. 0.3.8 and later versions change a project as soon as they open it, and you cannot undo this. Photos edited in 0.3.7 or earlier look different, because ALDRT replaces OpenDRT and LMMSE replaces RCD. Thumbnails render again after the update. Projects from 0.2.9 or earlier do not open in 0.3.

### components: Open-source components

AltRaw is released under the Apache License 2.0 (Apache-2.0) and uses these projects. The releases from 0.1.2 to the 0.3.8 Preview were under GPL-3.0-only. The AI Denoise model is under GPL-3.0 and CC BY 4.0, the licenses of the RawNIND weights. The full list and the licenses are in [THIRD_PARTY_NOTICE.txt](https://github.com/zidage/AltRaw/blob/main/THIRD_PARTY_NOTICE.txt).

- **RAW and metadata**: LibRaw, Lensfun.
- **Images and data**: OpenImageIO, OpenCV, OpenColorIO, DuckDB.
- **Interface**: Qt, QuickQanava.
- **GPU**: Vulkan, MoltenVK.
- **Color**: ACES 2.0 output transforms (aces-core), rawtoaces-data. ALDRT is written from the tone curve of Naka and Rushton (1966), ITU-R BT.2390 and BT.2408, and the ACES Reference Gamut Compression.
- **Film**: spectral_film_lut by Jan Lohse, spektrafilm by Andrea Volpato, fotufilm-engine, Realistic Film Grain Rendering (IPOL 2017).
- **AI**: SAM 2.1, S3OD, DINOv3, CLIP, RawNIND (UtNet2), ONNX Runtime, DirectML.
- **Demosaicing**: LMMSE written from Zhang and Wu (2005), DemosaicNet (Gharbi et al., 2016).
- **Highlights**: Written from Zhang and Brainard (2004).
- **Trademarks**: ACES is a trademark of A.M.P.A.S. AltRaw is an independent project and is not affiliated with or endorsed by A.M.P.A.S., the Academy Software Foundation, or the other authors named here. Film names such as Kodak and Fujifilm are trademarks of their owners and identify the films that Film Print simulates.

### credits: Photo credits

Photos from discuss.pixls.us are used under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license, and the screenshots that show them are shared under the same license.

- **Arches National Park (Utah, USA)**: by LaurentFromSF, discuss.pixls.us, CC BY-SA 4.0.
- **Canyon at sunset**: by jeremyrh, discuss.pixls.us, CC BY-SA 4.0.
- **Aqueduct in the Bergpark**: by mino, discuss.pixls.us, CC BY-SA 4.0.
- **LUT browser**: photos by Ryan Breitkreutz (@ryanbreitkreutz), from the free RAW photos of Signature Edits.
- **Home page**: zidage.

- **Chromaticity diagram**: adapted from [CIE 1931 standard observer data](https://doi.org/10.25039/CIE.DS.xvudnb9b), CC BY-SA 4.0.
- **Typeface**: [Manrope](../assets/manrope-OFL.txt), SIL OFL 1.1.
