# Reference Viewer 3D

<p align="center">
  <img src="resources/images/readme.png" alt="Reference Viewer 3D" width="900">
</p>

Reference Viewer is a desktop app for sculptors. Open a scan, line it up
with the clay on your stand and check a proportion. You can mark the
distance from chin to brow, turn the head in profile and take a second
measurement without losing the first.

[Download the viewer](https://github.com/mahbodez/Sculpting-Reference-Viewer-3D/releases) · [Install from source](#running-from-source) · [Viewer tools](docs/viewer-tools.md) · [GPU and DLSS setup](docs/gpu-rendering.md)

## First steps

1. Drag an OBJ, STL, glTF or GLB file into the window. Press `F` to fit
   the model in the view. If it opens on its side, set the up axis in
   the **Model** panel.
2. Drag with the left mouse button to orbit. Pan with the right or middle
   button. The wheel zooms towards the point under the cursor.
3. Press `P` for an orthographic view when you want to compare proportions
   without perspective. Use `1` through `6` for the front, back, left,
   right, top and bottom views.
4. Press `M` and click two points. Name the measurement in the panel.
   For OBJ and STL, set the scale and unit before you use the number
   on a real piece. glTF uses metres.
5. Press `Ctrl+S` to save a session beside the model. Open the model
   again and the viewer picks up where you left off.

<img src="docs/images/workspace.png" width="900" alt="A fluted vase in the viewport beside the Model panel, with the other panel tabs along the bottom">

*Use the tabs below the Model panel to switch to Shading, Measure or Render.*

## Features

### Study the surface

For a quick look at the form, choose **Matcap** in **Shading**. Drag the
sphere below the gallery to turn the highlights. Double-click to reset
the grading. You can also drop a matcap image onto the window.

To see where the shadows fall, choose **High Quality**. Hold `Shift` and
drag with the right mouse button to move the lights together. Drop an
`.hdr` or `.exr` file onto the window to light the model with an HDRI.
A pedestal catches the shadow beneath the model.

Try **Contour** to follow a curve across the surface. For a single cut,
press `Ctrl+K` and drag the rail on the right of the view. You can keep
either side of the cut or isolate a thin slice.

| Contour shading | Cross-section |
| --- | --- |
| <img src="docs/images/contour.png" width="285" alt="Contour lines follow the flutes and bunch up near the base"> | <img src="docs/images/cut.png" width="285" alt="A vertical cut exposes the vase walls and foot"> |

[Shading and lighting](docs/viewer-tools.md#viewing) · [Matcap controls](docs/viewer-tools.md#matcap-controls) · [Cross-sections](docs/viewer-tools.md#cross-section)

### Compare two models

Open the first model with `Ctrl+O`, then use `Ctrl+Shift+O` to add the
second to the same scene. Alt-click the object you want to move and
press `T` for the transform handles. Lower one object's **Solidity** to
see the other through it.

If the models use different units, **Normalize Objects** matches their
longest dimensions. To compare several angles, save named camera views
and use `[` and `]` to step through them.

[Objects and transforms](docs/viewer-tools.md#objects) · [Camera controls](docs/viewer-tools.md#camera) · [Orientation](docs/viewer-tools.md#orientation)

### Mark up a reference

Press `A` to draw on the surface. Try a line along the collarbone or a
circle around a landmark. The marks disappear behind the model as you
turn it. Press `E` to erase part of a stroke.

Measurements start locked. Click the padlock beside a measurement to
adjust its endpoints. Drag a handle along the surface, or hold `Ctrl`
(`Cmd` on macOS) to move it in depth. `Ctrl+Z` undoes the last edit even
if you've moved the camera since then.

[Measurements](docs/viewer-tools.md#measuring) · [Annotations](docs/viewer-tools.md#annotating) · [Sessions](docs/viewer-tools.md#sessions)

### Plan a figure or change its pose

Use **Armature** to work out where to bend the wire for a figure.
Press `R` and click along a limb to lay out a chain, or follow a guided
preset to place the joints from visible landmarks.

To change the pose of a rigged glTF or GLB, drag a joint in **Pose**.
For a scan without a rig, fit the **Humanoid** preset or build a skeleton
from your armature. Choose **Auto-skin → Skin to Model** so the mesh
follows the bones.

In **Forms**, mark landmarks for the pelvis, ribcage or head. Switch on
**Ghost** to see how those masses sit inside the figure. For a hand,
knee or another shape, choose **Freeform** and place four points that
enclose a volume.

[Armatures](docs/viewer-tools.md#armature) · [Posing and skin weights](docs/viewer-tools.md#pose) · [Forms](docs/viewer-tools.md#forms)

### Find the main planes

Start with **Simplify Normals** to see where the light breaks across a
form. The silhouette stays the same. Switch to **Simplify Geometry** to
see how the outline changes when you build up masses with **Additive**
or cut them back with **Subtractive**.

Turn **Detail** down until you can read the broad shapes, then bring it
up a little at a time. You can record the stages, scrub through them
and export a GIF, MP4, AVI or WebP. GIF works out of the box. The other
formats use FFmpeg.

Both modes preserve the original mesh. Measurements and annotations stay
on that surface, so they can sit a little above or below a simplified face.

[Plane fitting, detail and smoothing](docs/viewer-tools.md#planes) · [Recording and export](docs/viewer-tools.md#viewing)

### Arrange your workspace

Right-click the viewport and choose **Customize Menu…** to pick commands
and drag them into order. For a panel of your own, press `Ctrl+Shift+N`,
then Alt-drag the controls you use most into it. The copies stay in sync
with the originals. The viewer saves your layout with the session.

[Panels](docs/viewer-tools.md#the-interface) · [Hotkeys](docs/viewer-tools.md#hotkeys) · [Preferences](docs/viewer-tools.md#preferences)

### Human Skin

Choose **Shading → Mode → Human Skin** and pick a tone close to the one
you want. Turn the model under the light as you adjust it. **Roughness**
changes the broad highlight, while **Oiliness** adds a narrower one.
Reflection strength controls how much light the surface reflects.
You can edit the skin colour, undertone and exposure from any preset.

For a close-up, start with **Pore size** and **Surface detail**. The first
sets the spacing between pores and the second sets how deep they look.
The viewer generates pores and furrows directly on the surface, even on
a scan with no UVs. You'll see the most detail in highlights, less in
diffuse light and none in the light that scatters through the skin.

**Tone variation** breaks up even areas of colour. **Blood / flush**
adds warmth to patches of skin, creases and backlit edges. **Peach fuzz**
gives the silhouette a soft rim.

Four controls start at zero. Try **Freckles** for small, flat brown spots
or **Moles** for a few darker, slightly raised marks. **Acne** adds raised
red bumps with shiny tops, some with a pale centre. **Blemishes** adds
broader patches of redness or dry, dull skin. The spots scale with pore size.

**Body Regions** lets you change where those effects appear. You could
make the head shinier without changing the legs,
or bring out veins on the hands. Each region has its own multipliers
for marks, oiliness, flush and veins. Use a humanoid skeleton to locate
the limbs. Without one, the viewer estimates regions from the height of
a standing figure. For a bust or a single hand, choose **The whole model
is one region**.

To check how light passes through an ear, turn on **Refine while idle**
and pause for a moment. After 200 ms, the viewer starts tracing soft
shadows from both lights, one diffuse bounce, subsurface diffusion and
backlighting based on the mesh's thickness. An HDRI can light the skin
from the whole room. The angular radius of each light sets the softness
of its shadows.

**Scattering depth** and **Pore size** both depend on the model's radius.
If you switch from a full figure to a head, revisit both settings.
Scattering colour changes how far each colour travels through the surface.
Holes or overlapping shells can let light leak through. Closed meshes
give the most dependable results.

The sample counter stops at your chosen limit (64 by default). Changing
the camera, lighting, material, clipping, geometry or viewport size starts
a fresh image. Lower the refinement resolution for a quicker look, then
use **1.0 × viewport** for a final reference. Screenshots capture the
current refinement. Ghost mode and form-stage videos use the fast preview.

The [skin renderer notes](docs/skin-renderer.md) explain the RGB diffusion
model and its limits.

### Render

Press **Shift+F12** to see a path-traced preview as you work. Turn the
model and the viewer draws a coarser image to keep up. Pause and you'll
see the grain clear. The first render after an upgrade can take tens of
seconds while the viewer compiles and caches the rendering kernels.

For a still, press **F12** or choose **Render → Render Image**. Press
**Esc** to stop. You can adjust exposure and the view transform in the
Render window without tracing the scene again.

**Choosing a device**

On Windows with an NVIDIA GPU, choose **Render → Method → Render device →
GPU (NVIDIA CUDA)**. The Windows download includes CUDA path tracing, and
so does a source install with the `gpu` extra. The choice applies to
previews and final renders. The denoiser has its own device setting. The
macOS download traces rays on the CPU.

On Windows with an RTX GPU, **Rendered Viewport → DLSS Super Resolution**
can help if the preview lags as you orbit. It reconstructs the full view
from fewer traced pixels. Your final render keeps its chosen resolution.
The [GPU setup guide](docs/gpu-rendering.md) walks through all three NVIDIA
features, starting from the Windows download.

**What will the image look like?**

PBR, Lambert, Phong, Blinn-Phong and High Quality use the materials you
chose in **Shading**. The studio key and fill follow **Light softness**,
and the HDRI lights the scene if enabled. Human Skin carries over the
pores, marks, vessels, highlights, scattering, backlighting, exposure and
tone curve. If you're working in Matcap, Normals or Contour, choose the
clay colour and shine in **Render**.

**Setting up a render**

- Pick **Preview**, **Draft**, **Final** or **Production** to set the
  sample count, noise threshold, bounces and denoising together. A flat
  background often reaches the noise threshold early, leaving more work
  for fine details.
- In **Output**, choose a size from 720p to A4 at 300 dpi or match the
  viewport. Enable the **safe frame** to see the crop and the action-safe
  and title-safe guides. **F12** renders the area inside the frame.
- Under **Method**, choose **Progressive** to see the whole image improve
  with each pass. **Bucket** finishes one tile at a time in spiral,
  Hilbert, row or random order.
- **Denoising → Auto** chooses an available filter and shows you which
  one. The options include Intel Open Image Denoise, NVIDIA OptiX and
  the built-in filter.
- Open **Light paths** to adjust bounces, **Camera lens** for depth of
  field, **Film** for the pixel filter or **Colour** for the view
  transform, exposure, contrast and gamma.

**Optional relighting**

**DLSS 5 Neural Rendering** relights the denoised image. It needs a
GeForce RTX 50 series GPU and the [Neuroframe Engine](#getting-the-neural-rendering-engine).
Set **Preferences → Folders → Neural engine** to your Visual Enhancer
folder. **Enhance the render** adds a **Neural** pass to the Render window.
**Enhance the rendered viewport** applies the effect as the view refines.
Use **Mask** to keep the background unchanged. You can mask the input
or the output and feather the edges.

**Saving the result**

Press **Ctrl+S** in the Render window to save an 8- or 16-bit PNG or an
OpenEXR file. **Save all passes** puts the beauty, denoised, albedo,
normal and depth passes in one multilayer EXR.

For the details of sampling, lighting and colour, see the
[path tracer notes](docs/path-tracer.md).

---

## Install

For Windows or Apple Silicon macOS, download the archive for your system
from [Releases](https://github.com/mahbodez/Sculpting-Reference-Viewer-3D/releases).
The Windows download includes CUDA path tracing and DLSS Super Resolution.
To switch them on, and to add DLSS 5 Neural Rendering, follow the
[GPU setup guide](docs/gpu-rendering.md).

### Running from source

From the project folder, create the Conda environment once and start the viewer.

```bash
conda env create -f environment.yml
conda activate refview
python run.py
```

Next time, run just the last two commands. If you'd like to start the
viewer with a model and matcap already loaded, install the `refview`
command in the active environment.

```bash
pip install -e .
refview resources/models/Pose_02.obj --matcap resources/matcaps/clay_terracotta.png
```

Run `refview --help` for the startup options. You can pass several files
at once. The viewer recognises models, session files (`.json`) and matcap
images, just as it does when you drag files onto the executable or use
**Open with…**. Use `--matcap` or `--session` to specify a file's role.

### Desktop releases

Pushing a version tag such as `v2.10.0` starts the GitHub Actions release
workflow. It builds the Windows and Apple Silicon macOS archives and
publishes both on the release page.

### Requirements

The viewer uses PySide6 and OpenGL 3.3 core profile. To run it from source,
use Python 3.11 or later. The Conda environment installs NumPy, PySide6,
PyOpenGL and OpenEXR with pip to avoid conflicts between the Windows
runtime libraries in Conda and Qt wheels. OpenEXR reads `.exr` lighting
maps. The viewer can read `.hdr` files on its own.

PySide6 stays below 6.8 because newer Qt builds can fail on Windows
machines with an older MSVC runtime. The usual error is
`DLL load failed while importing QtCore`.

Numba compiles the path tracer using LLVM from the `llvmlite` wheel.
If Numba fails to load, you can still use the viewer. The Render panel
shows what went wrong. The `mitsuba-oidn` package supplies Intel Open
Image Denoise. OptiX loads from the NVIDIA graphics driver.

#### Getting the Neural Rendering engine

You only need this engine for **DLSS 5 Neural Rendering**. For a faster
viewport preview, follow the [DLSS Super Resolution guide](docs/gpu-rendering.md).

Neural Rendering requires a GeForce RTX 50 series GPU, a current driver
and the Neuroframe Engine from Visual Enhancer. The desktop archives
leave out the engine. You can point the viewer to a local copy. If you
use the Windows download, the [GPU setup guide](docs/gpu-rendering.md#4-dlss-5-neural-rendering)
covers the same steps. This version needs the engine's ABI 11 (model 1.4.0).

1. Download the latest `Visual.Enhancer.v*.zip` from the
   [Visual Enhancer releases](https://github.com/Merserk/dlss5-visual-enhancer/releases/latest)
   (about 700 MB; only a few files are needed).
2. In the zip, open `bin/runtime/dlssnr/`. It holds the three DLLs and the
   two license files.
3. Either copy those five files into `resources/dlssnr/` in this repository
   (which a release build then bundles), or unzip Visual Enhancer anywhere
   and set **Preferences → Folders → Neural engine** to its folder. The
   Visual Enhancer folder, its `bin` or `bin/runtime`, or the `dlssnr`
   folder itself all work.
4. Open the Render panel: the Neural Rendering group should show
   *✓ DLSS 5 Neural Rendering (Neuroframe Engine …)*. Tick **Enhance the
   render** and press `F12`.

If you bundle the engine, keep both licences beside the DLLs. Merserk's
`LICENSE-Merserk.txt` covers `neuroframe_engine_neural_rendering.dll` and
`neuroframe_caller.dll` under the MIT licence. NVIDIA's
`LICENSE-NVIDIA-DLSS.txt` covers `nvngx_dlssnr.dll`.

To check the engine on your GPU, run
`REFVIEW_NEURAL_ENGINE=resources/dlssnr pytest tests/test_trace_neural.py -k real`.

---

## Resources

```
resources/
  matcaps/   any PNG/JPG dropped here appears in the Matcap gallery
  hdris/     any .hdr/.exr here is offered in the Light group's HDRI list
  models/    the default folder the file dialog opens in
  dlss/      optional Windows bridge and runtime for DLSS Super Resolution
  dlssnr/    optional Neuroframe Engine DLLs for DLSS 5 Neural Rendering
```

Regenerate the bundled matcap set (analytic sphere renders, no downloads):

```bash
python tools/generate_matcaps.py
```

Point `REFVIEW_RESOURCES` at another directory to use your own library.

---

## Layout

| Directory | What lives here |
| --- | --- |
| [core](src/refview/core/) | File readers, geometry, cameras, objects, rigs, measurements, undo and sessions. You can test this layer without Qt or a display. |
| [render](src/refview/render/) | OpenGL calls, textures, shader programs and offscreen targets. The [GLSL files](src/refview/render/glsl/) include the skin and section shaders. |
| [trace](src/refview/trace/) | CPU and CUDA kernels, render jobs, film, colour, denoising and the two DLSS integrations. The tracer takes NumPy arrays and settings and returns a film without using Qt or OpenGL. |
| [ui](src/refview/ui/) | The viewport, navigation, tools, panels and background tasks. Panels update shared settings in `ViewerState` and signal the viewport to repaint. |
| [tools](tools/) | Matcap generator, path tracer benchmark and Windows DLSS build scripts. |
| [tests](tests/) | Tests for the viewer, renderer and interface. |

### How edits and overlays work

Undo commands record changes to attributes and additions, removals or
replacements of items. An edit to the object hierarchy can affect several
objects at once. Deleting a parent, for example, can give its children a
new parent. For these edits the viewer stores the object list before and
after the change.

The OpenGL renderer restores its state before Qt paints the overlay on
the same context.

Qt draws measurements and the armature in screen space with `QPainter`.
That keeps labels legible at any zoom. You can still see the wire inside
a figure because the viewer dims the parts behind the surface. It casts
one ray per node to test visibility and caches the result for that view.

A brush stroke needs to disappear when you turn the painted side away.
Each segment becomes a quad on the mesh. The vertex shader widens the
quad in screen space so the stroke keeps its width in pixels as you zoom.
The section contour uses the same shader.

Picking has to keep up with every click, hover and brush sample. The
viewer sorts triangles along a Morton curve and groups them into bounding
boxes. One vectorised pass tests the ray against all boxes. Only triangles
in the boxes it enters need a full intersection test. On a mesh with
500,000 triangles, this cut the time per ray from about 90 ms to 0.5 ms.

## Tests

```bash
pytest
```

## Changelog

Release notes live in [CHANGELOG.md](CHANGELOG.md).
