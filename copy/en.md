# Alcedo Studio website copy: English

Review notes:

- `- key: text` is one string. Do not change the key on the left.
- In the feature list, `### id: Title` starts a section. The paragraph under it is the
  section's one-sentence summary. `- **Term**: text` is one row of the section's table.
- `(0.3.8)` after a term marks a row that is new in 0.3.8.
- `[text](url)` is a link. `{version}` is replaced with the current version.
- `> text` under a section summary describes the screenshot of that section (image alt text).

## Site

- site.name: Alcedo Studio
- nav.features: Features
- nav.docs: Documentation
- nav.source: Source code
- nav.home: Home
- nav.language: 中文
- nav.download: Download
- nav.skip: Skip to content
- nav.label: Main
- footer.label: Site
- footer.issues: Report a problem
- footer.license: License
- footer.copyright: © 2026 Alcedo Studio
- footer.credits: Photo credits
- footer.background: The images on this site are screenshots of the Alcedo Studio editor.

- notfound.title: Page not found
- notfound.text: This page does not exist or has moved.

## Home page

- home.meta.title: Alcedo Studio: modern RAW editor for Windows, macOS, and Linux
- home.meta.description: Alcedo Studio is a free, open-source RAW editor and photo library for Windows, Apple Silicon Mac, and Linux. Download the installer, read the documentation, or view the source code.
- home.tagline: Modern RAW editor
- home.release: Version {version}, released on 10 December 2026.
- home.release.notes: Release notes
- home.download.windows: Download for Windows
- home.download.windows.note: Windows 10 or 11, x64, Vulkan 1.3
- home.download.mac: Download for macOS
- home.download.mac.note: Apple Silicon, macOS 13.3 or later
- home.download.linux: Download for Linux
- home.download.linux.note: x86_64 AppImage, experimental
- home.docs: Documentation
- home.docs.note: User guide
- home.source: Source code
- home.source.note: GitHub, Apache-2.0
- home.checksums: SHA-256 checksums
- home.all: All downloads
- home.warning: Back up every project file (.alcd) before you update. 0.3.8 changes a project as soon as it opens it, and you cannot undo this. Photos edited in 0.3.7 or earlier look different in 0.3.8.
- home.warning.link: Before you update
- home.older: Older versions
- home.features: Feature list
- home.cli: alcedo-cli command reference
- home.screenshot.alt: The Alcedo Studio editor, with a RAW photo of Mesa Arch, the selective color controls, and the color wheels
- home.screenshot.caption: Photo: Arches National Park (Utah, USA) by LaurentFromSF, discuss.pixls.us, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Edited in Alcedo Studio.

## Download page

- download.meta.title: Download Alcedo Studio for Windows, macOS, and Linux
- download.meta.description: Download Alcedo Studio {version} for Windows, Apple Silicon Mac, and Linux.
- download.title: Download
- download.stable.title: Alcedo Studio {version} Stable
- download.stable.windows: Windows
- download.stable.windows.note: Windows 10 or 11, x64, .exe installer
- download.stable.mac: macOS
- download.stable.mac.note: Apple Silicon, macOS 13.3 or later, .dmg
- download.stable.linux: Linux
- download.stable.linux.note: x86_64 AppImage, experimental
- download.stable.notes.title: Before you update
- download.stable.note.backup: Back up every project file (.alcd) first, for example to another disk. 0.3.8 changes a project as soon as it opens it, and you cannot undo this.
- download.stable.note.look: Photos edited in 0.3.7 or earlier look different, because ALDRT replaces OpenDRT and LMMSE replaces the RCD demosaic. If your finished work has to keep its look, export it from 0.3.7 first.
- download.stable.note.vulkan: The GPU and its driver must support Vulkan 1.3. Update the GPU driver first. For a GPU without Vulkan 1.3, use the [0.3.8 Preview]({legacy}), the last version with CUDA, OpenCL, and Metal.
- download.stable.note.linux: Linux: Vulkan 1.3, Wayland or X11, and glibc 2.35 or later. On Ubuntu, install libvulkan1 and libopengl0. Make the file executable with `chmod +x` before you start it. AI features are not available yet, and the in-app update does not cover the AppImage.
- download.stable.note.report: If you find a problem, [report it on GitHub]({issues}) with the files of the log folder (Settings > About opens it).
- download.checksums: SHA-256 checksums
- download.notes: Release notes
- download.older: Older versions are on [GitHub Releases]({releases}).

## Features page

- features.meta.title: Features of Alcedo Studio {version}
- features.meta.description: All features of Alcedo Studio {version}: RAW decoding, AI Denoise, DCP camera profiles, scene-referred color with the ALDRT display transform, node-based grading, Inspect cards and the color probe, AI Masks, Film Print spectral film simulation, LUTs, the Vulkan render engine, the photo library with mounted folders and Project Maintenance, search, versions and edit presets, export, and alcedo-cli.
- features.title: Features
- features.summary: All features of Alcedo Studio {version}, by area.
- features.image.alt: The Library in Justified rows, with the album inspector on the right
- features.contents: Contents

### raw: RAW decoding

Alcedo Studio reads RAW files with the project's fork of LibRaw.

> The RAW Decode page of the Develop node: camera profile, white balance, and lens calibration with the detected lens, next to a photo of water lilies

- **Cameras**: Canon, Nikon, Sony, Fujifilm, Panasonic, OM System, Leica, Hasselblad, Phase One (including the 150 MP IQ4), Pentax, Sigma, and DNG files from phones and drones. See the [supported cameras](https://github.com/zidage/AlcedoStudio/blob/main/docs/supported_cameras.md) and [supported formats](https://github.com/zidage/AlcedoStudio/blob/main/docs/supported_raw_formats.md).
- **Nikon HE**: High Efficiency NEF files from the Z 8, Z 9, Z 6 III, and Z 50 II.
- **Camera color**: Camera color matrices, with spectral data from rawtoaces-data for some cameras. DNG files use their own HueSatMap and LookTable.
- **DCP camera profiles**: Set a DCP folder in Settings > LUTs and Color Management. The Camera Profile section of the RAW panel matches the profiles to the camera, and the tone curve of the selected profile loads into the Tone Curve. You supply the DCP files, for example the CameraProfiles folder of Lightroom Classic or the profiles of Adobe DNG Converter. The result can look different from Adobe Camera Raw and from the camera.
- **Demosaicing** (0.3.8): LMMSE is the default for Bayer sensors, written from the paper of Zhang and Wu (2005). On a 6064 × 4040 frame it takes 12.0 ms where RCD, the previous default, took 36.9 ms, and it needs about a ninth of the GPU memory. Neural is the default for X-Trans sensors and also works with Bayer files. It is a small neural network distilled from DemosaicNet that runs on the GPU. Legacy is the X-Trans interpolation.
- **AI Denoise**: Removes noise from Bayer RAW photos and demosaics them, in the editor and in export. Download the model in Settings > AI Models, then turn on AI Denoise in RAW Decode. It runs on DirectML on Windows and on the Apple Neural Engine on Apple Silicon. To turn it on for several photos, copy and paste the RAW Decode settings. If AI Denoise fails, the editor and the export item show the error, and you can turn AI Denoise off there. Not available on Linux.
- **Highlight reconstruction** (0.3.8): A local censored Gaussian estimate, written from the paper of Zhang and Brainard (2004).
- **White Balance Eyedropper** (0.3.8): Click a neutral point of a RAW photo to set Temperature and Tint.
- **Lens correction**: Lensfun profiles for distortion, lateral chromatic aberration, and vignetting, with Lanczos-3 resampling. Auto mode checks the lens name and the focal length of the shot before it uses a profile, and finds the built-in lens of the Fujifilm GFX100RF, Ricoh GR III, and Ricoh GR IIIx.
- **Other image files**: JPEG, PNG, TIFF, and OpenEXR. The embedded color profile converts the image into ACES. OpenEXR, PQ, and HLG images are marked as HDR.

### color: Scene-referred color

The image is scene-referred in 32-bit floating point from decoding to the last step, where the display transform forms the picture for your display.

- **Precision**: 32-bit floating point in all steps.
- **Grading space**: ACEScc, with AP1 primaries.
- **Display transform**: ALDRT, ACES 2.0, or Film Print. For ALDRT and ACES 2.0, set the target color space, transfer function, and peak luminance.
- **ALDRT** (0.3.8): The Alcedo display transform, and the default. Its highlights take after Kodak 5207 negative printed on 2383 print film: bright colors fade smoothly to white and keep their hue. Shape it with seven sliders: Contrast, Mid Grey, Purity, Highlight Roll-off, Dye Coupling, Hue Flow, and Gamut Hue Flow. Each encoding space (Rec.709, P3-D65, Rec.2020) works with each transfer function. A 45 MP frame renders in 5.15 ms on an RTX 3080 Laptop GPU, where OpenDRT took 13.74 ms.
- **Output targets**: Rec.709, Display P3, and Rec.2020, with PQ and HLG.
- **HDR preview**: On a Mac with an HDR display, the editor shows the HDR result (EDR).
- **Windows color management**: The editor, the comparison view, LUT previews, and the thumbnails of the Library, filmstrip, and search convert to the ICC profile of the monitor that shows them. Settings > LUTs and Color Management shows the profile in use.
- **Contrast**: An S-curve on OkLab lightness. It keeps brightness and hue.

### nodes: Node-based editing

The edit of each photo is a node graph. Each Color Grade node has its own adjustments and its own masks.

> The Nodes panel with Develop, five Color Grade nodes with their masks, and DRT, next to a photo of a canyon at sunset

- **Node chain**: Develop → any number of Color Grade nodes → Display Transform.
- **Develop**: RAW decoding, white balance, lens correction, and crop. Its result is the scene-referred image.
- **Color Grade**: Tone, tone curve, color wheels, selective color, detail, and masks. A Color Grade with masks changes only the masked area.
- **Display Transform**: ALDRT, ACES 2.0, or Film Print.
- **Node editing**: Add, connect, rename, select several, and delete nodes. Each change is a history step and is saved with the version.
- **Hide a layer**: The eye button on a Color Grade row hides it, and a hidden layer is not processed. A Color Grade without connections is kept in the document.
- **Lock**: The default grade layers are locked. You can lock any layer.

### tools: Adjustments

The adjustments of the selected node are on the panel at the right of the editor.

> The Tone Curve and the Whites and Blacks sliders of a Color Grade node, next to a photo of water lilies

- **Tone**: Exposure, contrast, highlights, shadows, whites, and blacks. Highlights and Shadows use local tone mapping.
- **Tone math**: The Shadows lift keeps black, so strong lifts do not make the shadows grey or brighter than the midtones. Whites and Blacks change only their own side of middle grey, by up to 3 stops. Shadows and Highlights apply before the Tone Curve.
- **Sliders**: Each slider has a value field and resets on a double click. Exposure drags from −5 to +5 EV and accepts −10 to +10 EV. Highlights accepts down to −150 and Shadows up to +150.
- **Tone curve**: An RGB curve and separate red, green, and blue curves. The plot shows the histogram of the curve input and stop marks from middle grey. A right click removes a point.
- **Curve presets**: Linear, Soft Contrast, Medium Contrast, Strong Contrast, Cl. Digit, and curves sampled from Kodak 2383, Velvia 50, and Ektachrome E100.
- **Default look**: New RAW imports use Cl. Digit, a curve shaped after the RawTherapee default curve. In Settings > Default Behavior > RAW Import, set the exposure, saturation, curve preset, display transform, and lens correction of new RAW imports. The default saturation of new imports is +15.
- **Color wheels**: Lift, Gamma, and Gain for shadows, midtones, and highlights, and Offset for all tones. Master values are in EV.
- **Selective color**: Adjust colors in eight named bands: Red, Orange, Yellow, Green, Aqua, Blue, Purple, and Magenta. The rails show the colors of the selected hue. HSL adjustments from earlier versions keep their bands and their result.
- **HSL Eyedropper** (0.3.8): Click a color on the photo to select its band.
- **Detail**: Clarity and sharpening.
- **Crop and rotate**: The crop frame is the output image. Rotate from the zones outside the corners of the frame; a finer grid shows while you rotate. The aspect setting is saved with the crop.

### inspect: Inspect cards, color probe, and comparison

The top of the left panel of the editor shows up to three scopes beside the photo.

- **Inspect cards** (0.3.8): Up to three cards. Choose each from Navigator, Histogram, Waveform, RGB Parade, and Vectorscope, and reorder or fold them.
- **Photo info** (0.3.8): A strip above the cards shows the file name and the EXIF of the open photo.
- **Color probe** (0.3.8): Move the pointer over the photo to see its color values in a row above the filmstrip. Each scope and the Tone Curve mark the same point.
- **Probe keys** (0.3.8): Press P to pin the point under the pointer (up to four), Shift+P to clear the pins, and Alt+P to turn the probe off or on.
- **Comparison** (0.3.8): A and B show in the editor viewport, so zoom, pan, actual pixels, and fit work while you compare. Each scope card and the color probe can read side A or side B.
- **Scopes**: Filled channels and clipping marks.

### masks: Masks and AI Masks

A Color Grade node can have several masks. Its adjustments apply only inside them.

> A new AI Mask that selects the sky, with Feather and Expand, over a photo of an aqueduct in a forest

- **Mask types**: Linear gradient, radial gradient, and AI Mask.
- **AI Masks**: Select the subject, background, sky, or people with one click, or any object with points, a drawn path, or a box. Add and subtract selections, include or exclude individual people, and set Feather and Expand. A red overlay shows the selection.
- **AI Mask steps**: The AI Mask tool has its own Undo and Redo. Confirm saves the result as one history step. Saved AI Masks are kept in the project and render without the models.
- **Luminance/Hue Range**: Restrict any mask by brightness and hue, with two-handle bars, number fields, softness, and a saturation threshold.
- **Show selection**: Shows the area that a mask covers. It is on by default for each mask.
- **Mask controls**: Position, radius, rotation, inner and outer feather, opacity, and invert.
- **Mask groups**: The Mask Groups panel shows each Color Grade as a group, with a thumbnail of each mask.

### film: Film Print

Film Print is a spectral film simulation that is used as the display transform. [How Film Print works](https://github.com/zidage/AlcedoStudio/blob/main/docs/roadmap/alcedo_studio/edit/film_simulation/film_simulation_explained.md) (in Chinese).

> Film Print with the negative film browser open and Kodak Portra 800 selected, over a photo of Victoria Harbour at night

- **Method**: Film Print reconstructs a spectrum for each pixel, exposes each film layer through its spectral sensitivity, adds light spread and halation, and develops the layers along their characteristic curves with interlayer inhibition.
- **Negative films**: 30 color negative films: 20 Kodak, 9 Fujifilm, and 1 Agfa.
- **Reversal films**: Fujichrome Velvia 50, Velvia 100, Provia 100F, Astia 100F, and Kodak Ektachrome E100, viewed on a light table.
- **Print**: Print any negative on one of 18 photographic papers and cinema print stocks, such as Kodak Endura Premier, Kodak Vision 2383, and Fuji Crystal Archive. Cine Look (Kodak Vision 2383) is a separate option. The output is Rec. 709 SDR.
- **Negative Scan**: A virtual scanner reads and inverts the negative, and ALDRT forms the SDR or HDR picture. Adjust scan exposure, contrast, cyan, magenta, yellow, and black. Neutral auto color keeps the balance of the full frame while you zoom and pan.
- **Scene Light**: As Shot by default. It follows the temperature and tint of the RAW white balance.
- **Film format**: 16mm, 35mm, or 70mm. The format sets the grain size relative to the frame. Smaller formats also enlarge light spread and halation.
- **Grain**: Forms in the film layers before printing or scanning, from the granularity data of the stock.
- **Stock browser**: Filter the stocks by process and brand. Each stock shows a color swatch.
- **Film data**: The digitized datasheets of spectral_film_lut and the Astia 100F profile of fotufilm (CC BY-SA 4.0). The data is included in the installer.
- **GPU**: Vulkan.

### luts: LUTs and finishing

Use the 113 film LUTs of the official packages or your own 3D CUBE LUTs, in any color encoding.

> The LUT browser in grid view, with a preview of each LUT on an aerial photo of a pool

- **Film LUTs**: 113 LUTs in the Spectral Film LUT and spektrafilm packages. Download them in Settings > LUTs. Their signatures are checked.
- **Your LUTs**: .cube files in the user LUT folder show under User. LUTs in nested folders are found.
- **Encodings**: 50 scene and display encodings for the input and output of each LUT, such as ACES, ARRI LogC3 and LogC4, Canon Log, Fujifilm F-Log and F-Log2 C, Panasonic V-Log, Nikon N-Log, Apple Log and Apple Log 2, DaVinci Intermediate, Cineon, sRGB, BT.1886, PQ, and HLG.
- **Display-encoded LUTs**: When a LUT outputs a display encoding, the ACES 2.0 inverse output transform brings the result back into the scene space.
- **Saved encodings**: Alcedo can store the encoding pair of a LUT. Copied adjustments keep the pair.
- **LUT browser**: Grid or list. Filter by category, source, brand, and print stock. Grid tiles and list rows preview each LUT on the open photo. Strength from 0 to 100%.
- **Grain**: Based on Realistic Film Grain Rendering (IPOL 2017). Strength from 0 to 200%. The grain scale does not change when you zoom.
- **Halation**: A red glow around edges with high contrast.
- **Diffusion**: A black mist filter. Bright lights get a soft glow, and midtone detail is kept sharp.

### engine: Render engine

Edits run as a graph on the GPU in 32-bit floating point, with Vulkan on Windows, macOS, and Linux. The preview updates while you drag and renders at full quality when you release.

> The Display Transform page with OpenDRT selected, over a photo of Victoria Harbour at night

- **Vulkan** (0.3.8): The only GPU backend. The GPU and its driver must support Vulkan 1.3. The first start checks Vulkan on the GPU and can take a few seconds longer.
- **macOS**: Vulkan runs through MoltenVK, which is included in the app.
- **Vulkan errors**: If Vulkan cannot start, Alcedo Studio shows the error and the log file, and then closes. Previous Release in that dialog opens the 0.3.8 Preview, the last version with CUDA, OpenCL, and Metal.
- **Caching**: The RAW decode, geometry, color conversion, masks, and Shadows/Highlights tone maps are cached by revision. Color Grade nodes and the display transform run again on every change.
- **GPU memory**: Color Grade nodes write to two RGBA32F buffers in turn, so the image buffers do not grow with the number of nodes.
- **Preview size**: 2560 px on the long edge while you drag, 4096 px at rest. When you zoom in, only the visible region renders, at up to 1:1.
- **First frame**: While the first frame of a photo renders, the editor shows a preview, the current render step, and the progress.
- **One pipeline**: The preview, thumbnails, analysis, and export use the same pipeline. Thumbnails and export use their own GPU resources, so they do not slow the preview.

### library: Library

The library is a DuckDB database inside one project file.

> The Library with color labels, Delete marks, and the By Custom Label filter in the inspector

- **Project file**: One .alcd file holds the folders, metadata, search indexes, and the full edit history of every photo. To back up a library, copy the file. Projects with databases over 2 GiB open, and saves stream the database.
- **Import**: RAW, JPEG, PNG, TIFF, and OpenEXR. Choose the file types for each folder. Files are recognized by content.
- **Drag to import**: Drag files or folders onto the Library or onto a collection.
- **Layouts**: Justified rows show the photos in rows of one height and keep each photo's shape. Camera, exposure, date, labels, and rating show on hover. Switch to the Classic grid in Settings > Language / Theme.
- **Album inspector**: Group the photos by date, camera, lens, label, and rating, and select a group to filter. Sections fold, and Camera, Labels, and Lens have a search field.
- **Collections**: Nested collections in a tree. Create and rename in place, drag to move, and see photo counts.
- **Mounted folders**: Mount a folder from the Collections sidebar. A mounted collection follows the changes on disk, and a photo keeps its edits when it moves inside the mount. Import Folder can remember whether to import or to mount.
- **Disks**: The Disk section of the sidebar groups the folders by drive and shows when a drive is offline. Reconnect a folder, locate a missing photo, or remove missing entries. Folder views show the subfolders above the photos.
- **Duplicates** (0.3.8): Import skips the files that a collection already has, and the import summary shows the skipped count. Turn this off with Skip duplicate imports in Settings > Default Behavior > Import.
- **Project Maintenance** (0.3.8): Open it from the sidebar to find duplicate entries, missing source files, and source files that changed after the import, and remove the entries that you select. Rated and edited photos are protected, and the photo files on disk are not deleted. Changed source files get a mark on their thumbnail. Contributed by ClearSights.
- **Ratings and marks**: Star ratings and edit marks on the photo cards. On larger cards, click a star to rate.
- **Rate in the editor** (0.3.8): Click the stars in the filmstrip header, or press 1 to 5, and 0 to clear the rating. Actual pixels is Ctrl+1 and fit is Home.
- **Color labels**: Seven color labels with your own names, and a Delete mark. Filter with By Custom Label. Set labels, the Delete mark, and ratings for the whole selection in the Inspector.
- **Sort and group**: By any field, import day, capture time, or last edit time. Groups fold and unfold.
- **Shooting heatmap**: A year of shooting activity. Click a day to filter.
- **Speed**: In a 2,943-photo library, one scroll step in Justified rows takes 4.6 ms, and cached thumbnails return in 3 ms after a zoom.

### search: Search and AI labels

All search runs on your computer.

> The search palette with commands, camera filters, and photo previews

- **Metadata search**: Camera, lens, date, ISO, focal length, aperture, shutter speed, and rating, in any combination.
- **Search terms**: "6.7" means June 7. "iso800" does not match ISO 8000. "dng" is a file type. Several terms must all match.
- **Natural-language search**: Multilingual CLIP models with an HNSW vector index. Download and turn them on in Settings > AI Models.
- **AI labels**: Labels are generated from the camera previews, about 16 times faster than in 0.3.5: 131 photos per second on an RTX 3080 Laptop GPU. The editor frees its GPU memory while labels are generated.
- **Search palette**: Recent searches, commands, filters, and photo previews in one window. Enter applies the search to the Library.
- **Search speed**: In a 20,000-photo library, the live preview takes about 12 ms and an applied search 13 to 21 ms, on a background thread.

### history: History and versions

Every adjustment is a step in a Git-like history that is saved in the project file.

> Compare view with a divider between the unadjusted photo and the current state

- **Versions**: Several named versions for each photo. Branch a new version from any step of the history.
- **Undo**: The history is saved in the project, so you can undo steps after a restart.
- **Edit presets**: Drag a version into Presets to save it as a preset, or drag a preset into Versions to apply it as a new version. Search the presets and preview them in a grid or a list. Apply a preset to several photos in the Library.
- **Preset files**: Export Version in the context menu saves a .alcpreset file that you can share. Apply a preset file directly, or add it to the preset browser.
- **Compare**: Before and after, or two versions. Side by side or with a divider, left and right or top and bottom.
- **Copy adjustments**: Copy a full look, or select versions, nodes, or single settings, including RAW decoding, white balance, lens correction, and crop. Pasting to many photos runs in the background.
- **Shortcuts**: You can change the keyboard shortcuts. Conflicts are checked.

### export: Export

Export uses the same pipeline as the preview.

> The Export tab of the Library: preset, destination, file naming, and metadata

- **Formats**: JPEG 8-bit, PNG 8 or 16-bit, TIFF 8, 16, or 32-bit, OpenEXR 16 or 32-bit float, and Ultra HDR JPEG.
- **Presets**: Standard, Web, Social Media, Email, Maximum Quality JPEG, 16-bit TIFF, and EXR Archive, or your own. A preset sets every option except the destination.
- **Size**: Original, long edge, bounding box, or print size with DPI.
- **File names**: Source name, date, camera, lens, aperture, shutter speed, ISO, rating, and a sequence number.
- **Metadata**: Keep or remove EXIF, the ICC profile, and GPS separately. Camera and lens serial numbers and the edit history are never written.
- **Export queue**: Add to Export Queue opens the Export tab. A photo can be queued again after an export. A photo whose file is missing is marked and left in the queue while the other photos export.
- **Queue speed** (0.3.8): GPU memory and the AI Denoise session are kept between the photos of a queue, so a long queue exports faster.
- **Destination**: The last export folder is remembered after a restart.

### cli: alcedo-cli and AI agents

alcedo-cli installs with Alcedo Studio and has a command for each action of the interface. Scripts, terminals, and AI agents such as Claude Code and Codex use it. [Command reference](https://github.com/zidage/alcedo-skills/blob/main/skills/alcedo/references/README.md).

- **Projects and library**: Create, open, and save projects. Import and mount folders. List, rate, label, select, and delete photos. Read metadata and thumbnails. Search, including natural-language search.
- **Folders and mounts** (0.3.8): Folder commands, `library.link`, and mount commands for Locate, Remove Missing Photos, and scan cancel.
- **Editing**: Open photos. Read and set any adjustment, or several in one step. Edit nodes and LUTs. Turn on AI Denoise. List Film Print stocks. Undo, redo, and read the history.
- **Versions**: Create, branch, switch, rename, and delete versions. List, save, and apply edit presets. Copy and paste adjustments between photos.
- **Output**: Render previews, export with the options of the export panel, and follow background tasks until they finish.
- **Sessions**: A headless session runs in the background for batch work. An agent can also work in the window that you use.
- **Control**: While an agent works in your window, your edit controls are locked. Pan, zoom, and scopes are still available. Stop ends the agent's control at once.
- **History**: Agent edits are marked in the history with the agent's note. You undo them as you undo your own edits.
- **Data format**: Commands take and return JSON. `alcedo-cli schema` lists the parameters and results of each command.
- **Alcedo skill**: The alcedo skill in [zidage/alcedo-skills](https://github.com/zidage/alcedo-skills) teaches an agent the commands and a loop of preview, inspect, and adjust. In Claude Code, run `/plugin marketplace add zidage/alcedo-skills` and `/plugin install alcedo@alcedo-skills`.

### models: AI models

The AI models run on your computer. Download them in Settings > AI Models, where each model shows its license, size, and download progress.

- **AI Masks**: SAM 2.1 (Hiera tiny) for points, paths, and boxes. S3OD with a DINOv3 image encoder for Subject.
- **AI Denoise**: A UtNet2 Bayer denoiser that Alcedo Studio fine-tuned from the public RawNIND weights (CC BY 4.0), trained on the Raw Natural Image Noise Dataset. It runs as an FP16 ONNX model.
- **Search and labels**: Multilingual CLIP models.
- **Loading**: Models load when a tool needs them.
- **Linux**: The AI features are not available on Linux yet.
- **Sky model**: The license of its training data is not clear. Read the model information before commercial use.

### app: Application

General features of the application.

- **Languages**: English and Simplified Chinese.
- **Welcome screen**: The most recent project shows as a preview, with a cover of its first photos, the photo count, the count of edited photos, and the capture date range.
- **Background tasks**: A status lamp in the top toolbar opens to show a running task or an error. Click the lamp to open or close it.
- **Side panels** (0.3.8): Drag the edge of a side panel of the editor to change its width, or drag past the minimum to fold the panel.
- **Errors** (0.3.8): Errors show in one notice with the cause and details that you can copy: render errors, failed photos on their export queue rows, import and save failures, and AI Mask, AI label, LUT, AI model, and mounted folder errors.
- **Logs**: Settings > About opens the log folder. Old log sessions are removed.

### requirements: System requirements

Alcedo Studio runs on 64-bit Windows, on Macs with Apple Silicon, and on x86_64 Linux, with Vulkan 1.3.

- **Windows**: Windows 10 or 11, x64, with a GPU and driver that support Vulkan 1.3.
- **macOS**: macOS 13.3 or later on Apple Silicon (M1 or later). Vulkan runs through MoltenVK, which is included in the app.
- **Linux** (0.3.8): Experimental. x86_64 with a Vulkan 1.3 driver, in a Wayland or X11 session. The AppImage is built on Ubuntu 22.04 and starts on distributions with glibc 2.35 or later. It needs the Vulkan loader and libOpenGL of the distribution (on Ubuntu: libvulkan1 and libopengl0). So far it has run on a software Vulkan driver only. The in-app update covers Windows and macOS: on Linux, download the new AppImage from the release page.
- **GPUs without Vulkan 1.3**: Use the [0.3.8 Preview](https://github.com/zidage/AlcedoStudio/releases/tag/v0.3.8-preview), the last version with CUDA, OpenCL, and Metal.
- **Memory**: 8 GB at least. 16 GB or more for large libraries.
- **Downloads in the app**: AI models and film LUTs are separate downloads in Settings.
- **Upgrading from 0.3.7 or earlier**: Back up every project file (.alcd) before you update. 0.3.8 changes a project as soon as it opens it, and you cannot undo this. Photos edited in 0.3.7 or earlier look different, because ALDRT replaces OpenDRT and LMMSE replaces RCD. Thumbnails render again after the update. Projects from 0.2.9 or earlier do not open in 0.3.

### components: Open-source components

Alcedo Studio is released under the Apache License 2.0 (Apache-2.0) and uses these projects. The releases from 0.1.2 to the 0.3.8 Preview were under GPL-3.0-only. The AI Denoise model is under GPL-3.0 and CC BY 4.0, the licenses of the RawNIND weights. The full list and the licenses are in [THIRD_PARTY_NOTICE.txt](https://github.com/zidage/AlcedoStudio/blob/main/THIRD_PARTY_NOTICE.txt).

- **RAW and metadata**: LibRaw, Lensfun.
- **Images and data**: OpenImageIO, OpenCV, OpenColorIO, DuckDB.
- **Interface**: Qt, QuickQanava.
- **GPU**: Vulkan, MoltenVK.
- **Color**: ACES 2.0 output transforms (aces-core), rawtoaces-data. ALDRT is written from the tone curve of Naka and Rushton (1966), ITU-R BT.2390 and BT.2408, and the ACES Reference Gamut Compression.
- **Film**: spectral_film_lut by Jan Lohse, spektrafilm by Andrea Volpato, fotufilm-engine, Realistic Film Grain Rendering (IPOL 2017).
- **AI**: SAM 2.1, S3OD, DINOv3, CLIP, RawNIND (UtNet2), ONNX Runtime, DirectML.
- **Demosaicing**: LMMSE written from Zhang and Wu (2005), DemosaicNet (Gharbi et al., 2016).
- **Highlights**: Written from Zhang and Brainard (2004).
- **Trademarks**: ACES is a trademark of A.M.P.A.S. Alcedo Studio is an independent project and is not affiliated with or endorsed by A.M.P.A.S., the Academy Software Foundation, or the other authors named here. Film names such as Kodak and Fujifilm are trademarks of their owners and identify the films that Film Print simulates.

### credits: Photo credits

The backgrounds of this site are screenshots of the Alcedo Studio editor. Photos from discuss.pixls.us are used under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license, and the screenshots that show them are shared under the same license.

- **Arches National Park (Utah, USA)**: by LaurentFromSF, discuss.pixls.us, CC BY-SA 4.0.
- **Canyon at sunset**: by jeremyrh, discuss.pixls.us, CC BY-SA 4.0.
- **Aqueduct in the Bergpark**: by mino, discuss.pixls.us, CC BY-SA 4.0.
- **LUT browser**: photos by Ryan Breitkreutz (@ryanbreitkreutz), from the free RAW photos of Signature Edits.
- **Other photos**: by the Alcedo Studio developer.
