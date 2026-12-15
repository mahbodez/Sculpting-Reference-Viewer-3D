# Path tracer

Press `F12` to render a still or `Shift+F12` to see the same path tracer
at work in the viewport. Both use the unidirectional integrator in
`src/refview/trace/`. Numba compiles the Python kernels for the CPU or,
with CUDA installed, an NVIDIA GPU. The viewer loads the tracer on the
first render. The tracer itself has no Qt or OpenGL dependencies.

<img src="images/render.png" width="396" alt="Render Image, Rendered viewport and Show Render Window in the Render panel">

Before pressing `F12`, check **Output**. For a 1920 × 1080 PNG, pick
**Full HD 1080p** and leave **Scale** at 100%. Tick **Transparent
background** if you plan to place the render over another image.

<img src="images/output.png" width="396" alt="Full HD output with proportions locked, scale at 100% and PNG selected">

## Why our own

We wanted a freckle to land in the same place in the final render as
it does in the viewport. Reading the scene directly lets us reuse the
skin detail volumes, light rig, HDRI sampling tables and BVH builder.
It also lets us port the Human Skin shader one operation at a time.

We considered Cycles. At the time, using it from Python meant shipping
Blender's `bpy` binding. That added several hundred megabytes, tied us to
Python 3.13 while the viewer used 3.11, and brought a GPL-3 dependency
into an MIT project. Standalone Cycles lacked a Python binding.

## Compilation

The first CPU render after an upgrade can spend 15–20 seconds compiling
kernels. A progress card appears while you wait. Later launches typically
load the cache in about two seconds.

`trace/jit.py` configures the CPU kernels with `njit(cache=True, nogil=True)`.
Two fast-math assumptions stay off. If LLVM assumes every value is finite,
it can optimise away checks such as `x != x` that catch a bad sample.
The CUDA entry point lives in `trace/gpu.py`.

Each release gets its own cache so it can't load kernels from an earlier
version. Look under `%LOCALAPPDATA%\refview\numba-<version>` on Windows,
`~/Library/Caches/refview` on macOS or `$XDG_CACHE_HOME/refview` elsewhere.

A one-file PyInstaller build unpacks into a new temporary folder on every
launch, and numba's own cache locators key the cache on the source folder.
`jit.py` therefore installs a locator for frozen builds that ignores the
folder and relies on numba's frozen-build stamp (the executable's size and
time) to tell builds apart. It uses numba internals; if installing it fails,
the cache is turned off and the kernels compile on each launch.

When numba cannot be imported at all, `trace.available()` is false and the
Render panel shows `trace.unavailable_reason()` instead of a Render button.

## Scene

Before the first ray, `trace/scene.py` packs the scene into three named
tuples of arrays. This layout lets Numba cache kernels that read
`Geometry`, `Shading` and `Params`.

`Geometry` puts triangles from the model, pedestal, forms and section cap
in one flat BVH. The GPU skin renderer uses the same binned surface-area
heuristic in `core/bvh.py`. Traversal uses a 64-entry stack. Triangle
corners take single precision in storage, but the Möller–Trumbore
intersection test runs in double precision. Moving each new ray a few
ULPs along the geometric normal helps it avoid hitting its own surface.

A ray entering the visible side of a section through the cut hits the
cap. For a ghosted object, opacity determines the probability of keeping
a hit. At 25% opacity, for example, about one ray in four hits the surface.

`SceneCache` keeps the BVH, the body-region map and the HDRI's sampling
tables between renders, so a change of light or material does not rebuild
the geometry. `trace_settings_key()` lists exactly what changes the light in
the film. The rendered viewport restarts on those and ignores the safe
frame, output size, colour and denoiser settings.

## Materials

| Shading mode | Model | Pedestal and forms |
|---|---|---|
| Human Skin | the skin port (below) | diffuse, their own colour |
| PBR | principled: base colour, metalness, roughness, specular level and colour | principled, own colour |
| Lambert | principled with no specular lobe | the same |
| Phong, Blinn-Phong, High Quality | dielectric, F0 from the specular level, roughness from the shininess (as the GLSL maps it) | the same |
| Matcap, Normals, Contour | the Render panel's clay | the same |

The principled lobe is GGX, sampled from its visible normals (Heitz 2018),
with Schlick Fresnel and a Lambert base weighted by what the specular leaves.
An F0 of zero has no specular lobe at all.

The panels store sRGB colours. The tracer converts them to linear values
before lighting. The viewport shades the analytic materials in display
space, so you may see small differences between the two views.

## Lights

The key and fill from `core/lighting.py` act as discs. **Light softness**
sets their angular size, except in Human Skin, which has its own radius.
For the HDRI, the tracer picks a direction from the GPU skin renderer's
marginal and conditional distributions (`SamplingTables`) and reads the
full-resolution map there.

If you start from Matcap, adjust the rendered surface under **Lights and
Clay**. Try increasing **Clay roughness** to broaden the highlights.

<img src="images/lights.png" width="396" alt="Light softness above the clay colour, roughness and shine controls">

At each non-specular vertex the tracer takes one direct sample per light.
The power heuristic combines these with the BSDF sample. Only bounced
rays reach the ambient sky.

A white Lambert surface under the key gives us a brightness reference.
To match the viewport, the tracer multiplies the key, fill and HDRI by π
in every mode except Human Skin, which follows `skin.glsl`. The sky keeps
its original intensity in all modes.

## Integrator

`trace/integrator.py` follows one path per sample. At every non-specular
vertex it estimates direct light with next-event estimation and multiple
importance sampling. From the third bounce onward, Russian roulette can
end the path early. Diffuse, glossy and transmission bounces each have a
limit, and the total path length has one too.

If small bright specks persist, **Filter glossy** roughens glossy lobes
after a diffuse bounce. You can also switch off **Caustics** or clamp
direct and indirect contributions separately. Direct light starts
unclamped. A final check discards non-finite samples before they reach
the film.

Samples come from Owen-scrambled Sobol sequences (Burley 2020), indexed by
pixel and absolute sample number. Bucket and progressive renders therefore
produce bit-identical images with adaptive sampling off.

Pixel filters (box, Gaussian, Blackman-Harris) are applied by importance
sampling the filter in the primary ray rather than by splatting, so each
pixel is written by one tile and the tiles need no locks. The camera is the
viewport's, with thin-lens depth of field and orthographic projection.
`framed_camera()` (`core/render_frame.py`) narrows the field of view to the
safe frame when the output is letterboxed, so `F12` renders what the frame
shows.

## Human Skin

`trace/skin.py` is a port of `skin.glsl`. Relief, regions, marks (with the
same float32 hash, so the same freckle lands in the same place) and vessels
come from the same volumes the GPU reads. The pixel's ray cone replaces
`fwidth`, so pores fade with distance as they do in the viewport.

- **Specular.** Two GGX lobes, the skin's and the oil's, chosen by one-sample
  MIS against their mixture pdf. This removes the fireflies the narrow oil
  lobe caused under a small key light.
- **Diffuse.** Lambert, weighted by what the scattering leaves.
- **Subsurface.** Christensen-Burley disk projection, with the GPU's
  diffusion lengths. A probe ray along one of three axes (50% normal, 25%
  each tangent) finds up to four skin hits, one of which is kept by
  reservoir sampling. Light is estimated at that exit, and the path continues
  from a white-Lambert vertex there. A random walk was rejected because scans
  are open and non-manifold, where it leaks; the disk costs one probe ray
  instead of tens of steps.
- **Transmission.** A cosine-sampled ray about the inward normal finds the
  outward-facing exit. Beer attenuation along it is raised by blood and by
  the vessels, as in the GLSL.
- **Fuzz.** Evaluated in next-event estimation only, never sampled.

Full detail is traced to the first bounce. Marks are skipped where the pixel
footprint is larger than their cell.

Human Skin's tone curve is Reinhard after the skin exposure, as in the
viewport, so a render matches the refined view it was made from.

## Jobs

For a still, open **Render → Sampling**. The **Final** preset shown here
allows up to 512 samples per pixel. The noise threshold lets the tracer
stop earlier in areas that have already cleared up.

<img src="images/sampling.png" width="396" alt="Final sampling preset with 32 minimum samples and a noise threshold of 0.010">

On CUDA, a single worker uploads the compiled scene and launches one GPU
thread per pixel in each tile. Both devices call the same sample integrator
and accumulate the same film passes. The host combines tile sums, evaluates
adaptive convergence and checks for cancellation between launches.

On CPU, `RenderJob` (`trace/job.py`) runs `render_tile` on a thread pool of
`cores - 1` threads by default, below normal priority on Windows. The kernels
release the GIL, so the interface stays responsive.

**Progressive** covers the whole image in passes of 1, 1, 2, 4, 8, 16,
16, … samples. After each pass the tracer checks which areas still need
work. **Bucket** finishes one tile before starting the next, checking
after every 16 samples. You can visit tiles in spiral, Hilbert, row or
random order.

`Film` (`trace/film.py`) keeps each pixel's RGBA sum, sample count and a
separate sum for even-numbered samples. It can also record albedo, normal
and depth at the first surface hit for denoising and viewport reconstruction.

The two sums give a quick estimate of noise. Following Cycles, the tracer
takes the largest value of `|I - 2·I_even| / sqrt(I)` in each 8×8 block.
Once the block has enough samples and that value falls below the threshold,
the tracer skips it. Rendering ends when all blocks converge, the sample
budget runs out or the time limit expires. CPU workers check for cancellation
once per row. CUDA checks between launches.

## Colour

`trace/colour.py` applies exposure and contrast, then the view transform.
**Auto** picks Reinhard for Human Skin and Neutral for everything else.
You can also choose Standard, Neutral (Khronos PBR Neutral), Filmic
(an ACES fit) or Reinhard yourself.

<img src="images/film.png" width="396" alt="Film and Colour with View transform set to Auto and exposure at zero">

After sRGB encoding and gamma adjustment, the viewer fills uncovered
pixels with its background gradient. Choose **Transparent background**
to leave those pixels clear in PNG and EXR. EXR stores linear values
from before the view transform.

## Denoisers

The first two switches in **Denoise** work independently. To inspect the
raw preview while keeping a clean final image, turn off **Denoise the
rendered viewport** and leave **Denoise the render** on.

<img src="images/denoise.png" width="396" alt="Both denoising switches enabled, with Auto selected and quality set to High">

`trace/denoise.py` puts every denoiser behind one `DenoiseService`, which
runs them all on one thread so each GPU context stays on the thread that
made it. **Auto** tries, in order:

1. **Open Image Denoise on the GPU**, via the `mitsuba-oidn` wheel (CUDA on
   NVIDIA, Metal on Apple Silicon). The filter and its device buffers are
   kept between calls: 4K in about 0.2 s on an RTX 5070 laptop GPU.
2. **NVIDIA OptiX** (`trace/optix/`), through ctypes. `nvoptix.dll` or
   `libnvoptix.so.1` is found beside the graphics driver and its function
   table is queried for ABI 87 (the OptiX 8.0 headers). `abi.py`
   transcribes the structures that ABI uses, and `tests/test_optix_abi.py`
   checks their sizes and offsets. The HDR model runs with albedo and
   camera-space normal guides: 4K in about 0.3 s. Nothing is bundled; a
   machine without an NVIDIA driver simply does not offer it.
3. **Open Image Denoise on the processor.**
4. **The built-in filter** (`denoise_atrous.py`), an edge-avoiding à-trous
   wavelet guided by albedo, normal and depth. It always works and is
   clearly the weakest.

Every backend failure becomes an "unavailable" reason in the panel's
denoiser list rather than an error. The rendered viewport denoises a few
times a second on a GPU and about once a second on the processor.

## DLSS Super Resolution

When you orbit a model, the preview takes one sample per pixel at up to
one fifth of the viewport's width and height. On a 1920 × 1080 display
that's 384 × 216 pixels to trace. DLSS reconstructs the full-size view
from that frame. Fine details can look soft or noisy while you move.

When you stop, the input grows to at most 640 × 360 in this example.
Progressive sampling resumes, along with any denoising or Neural Rendering
you've enabled. Lower values on the resolution sliders still apply.
Final renders keep their own resolution.

On Windows, follow the [CUDA and DLSS setup guide](gpu-rendering.md),
then tick **Render → Rendered Viewport → DLSS Super Resolution** and
press `Shift+F12`. Sessions remember this choice. An RTX GPU can handle
reconstruction even when the CPU traces the rays. If a DLL is missing
or NGX reports an error, the ordinary preview takes over. The caption
tells you why. Toggle DLSS off and on to retry.

The [NVIDIA DLSS SDK](https://github.com/NVIDIA/DLSS) bridge uses a private
D3D11 device. The worker sends display RGB, projected first-hit depth,
camera motion in input pixels and the Halton offset used for the moving
frame. Changes to geometry, lighting or resolution clear the history.
The CUDA tracer keeps unchanged geometry on the GPU. Only one reconstruction
runs at a time, so the next frame uses the latest camera position even
if the mouse has moved several times.

## DLSS 5 Neural Rendering

The **Neural** pass changes the lighting in a finished image. After
denoising, `trace/neural.py` sends the picture to the Neuroframe Engine
from Merserk's Visual Enhancer. The engine needs three DLLs, all kept
outside the repository.

| File | Whose |
| --- | --- |
| `neuroframe_engine_neural_rendering.dll` | Merserk: the engine (MIT) |
| `neuroframe_caller.dll` | Merserk: its loader shim (MIT) |
| `nvngx_dlssnr.dll` | NVIDIA: the Neural Rendering runtime (DLSS license) |

`engine_dir()` looks for them in the Preferences' **Neural engine** folder
(a Visual Enhancer folder, its `bin`, `bin/runtime`, or the `dlssnr` folder
itself), then in `resources/dlssnr`, which `.gitignore` keeps out of the
repository and the release spec bundles with the rest of `resources/`.

The engine accepts images from 64 × 64 to 7680 × 4320. It receives
display RGB after exposure, contrast, the view transform and gamma.
The bridge passes an `(h, w, 3)` float32 array in [0, 1] and restores
the original alpha afterwards.

**Why keep a separate mesh mask?** A visible HDRI counts towards alpha.
`Film.hits` counts only camera rays that met a surface, so
`Film.mesh_pass()` can isolate the meshes even against an opaque sky.

With input masking, `masked()` shows the engine the meshes on black.
With output masking, the engine sees the whole scene. In both cases,
`composite()` adds the difference between the engine's output and input
back to the original image. That keeps black out of the edge pixels.
`feather()` approximates a Gaussian with three box blurs over
`mask_feather` pixels. The feather extends across both sides of the
outline for output masking. For input masking, multiplying by coverage
keeps it inside the mesh.

- **The CUDA context.** The engine joins the GPU's CUDA primary context and
  refuses one that does not schedule with blocking sync (FFmpeg's flag).
  The OptiX denoiser and Open Image Denoise retain that context first with
  the driver's default, so `share_cuda_context()` sets
  `CU_CTX_SCHED_BLOCKING_SYNC` on it with `cuDevicePrimaryCtxSetFlags_v2`
  (allowed while it is active) just before `dlss5nr_init_v2`.
- **The call.** `dlss5nr_init_v2(cuda_ordinal, runtime_dir, data_dir)` once
  per process (`data_dir` is `%LOCALAPPDATA%\refview\neural`, for the
  engine's caches), then `dlss5nr_process_v11(src, dst, w, h, params)`, host
  memory in and out. `RenderParameters` is the engine's ABI-11 struct (88
  bytes) for model 1.4.0. Its header isn't published, so the offsets come
  from the engine's own parameter check, and the test pins them. ABI 11
  dropped colour strength, tone preservation and face protection, and
  refuses tone, structure and skin outside [0, 1] or intensity outside
  [0, 2]. `render_parameters()` clamps to those ranges and sets
  `native_intensity` to the intensity up to 1, as Visual Enhancer does.
  A still sets `reset` every time and leaves the mask and motion off.
  `dlss5nr_release_session` frees the features before a picture of
  another size. The ABI is checked before any call is bound, so an engine
  of another version is reported by its ABI.
- **Never shut down.** The engine keeps NGX loaded for the life of the
  process: its author found that shutting NGX down or unloading it can wedge
  the driver. Every call runs under a watchdog (45 s a pass); a call that
  hangs, raises, or reports device loss or corruption marks the engine
  unusable until restart instead of calling into broken state again.
- **Threads.** One service thread (`NeuralService`), as with the denoisers:
  NGX is always called from where it started, one picture at a time.
- **Where it runs.** The Render window's **Neural** pass
  (`RenderController.enhance`), made after each denoise when **Enhance the
  render** is on and again 400 ms after a colour or Neural Rendering slider
  stops. The rendered viewport enhances each new denoised picture, one at a
  time, skipping pictures under 64 pixels (as they are while the view turns).
- **Testing.** `tests/test_trace_neural.py` drives the bridge with a Python
  stand-in for the DLL. Set `REFVIEW_NEURAL_ENGINE` to a Visual Enhancer
  folder to run its last test against the real engine.

## Limits

- GPU tracing requires the optional CUDA dependencies. The scene and a tile
  of film must fit in device memory. Select CPU for other hardware.
- No textures: the viewer's materials are uniform, so the tracer's are too.
- No motion blur, volumes or spectral rendering. Skin scattering is RGB
  diffusion, as on the GPU.
- Open, non-manifold scans can leak light through their holes in the
  transmission and subsurface lobes, as they can in the viewport.

## Where to change it

- A material parameter: `model_material()` / `furniture_material()` in
  `trace/scene.py`, the row layout in `trace/materials.py`.
- A new setting: `core/path_trace.py` (dataclass, `PATH_TRACE_RANGES`,
  presets), then `trace/scene.py` (`make_params`, and `trace_settings_key` if
  it changes the light), then the Render panel.
- A skin look change: port it from `skin.glsl` into `trace/skin.py` and keep
  `tests/test_trace_skin.py`'s parity checks passing.
- Performance: `tools/benchmark_pathtrace.py` prints compile time, rays per
  second and seconds per sample for a mesh, in both render methods.
