# GPU rendering, DLSS and Neural Rendering on Windows

This guide is for the Windows download, `ReferenceViewer.exe`. You don't
need Python, Git or a compiler. If you run the viewer from source, see
[Running from source](#running-from-source) at the end.

The viewer can use three NVIDIA features. Each one is optional, and the
viewer works without them.

| Feature | What it does | GPU you need | In the Windows download? |
| --- | --- | --- | --- |
| **CUDA path tracing** | Traces rays on the GPU for the preview and the final render. Usually much faster than the CPU. | Any NVIDIA GPU that a current driver supports | Yes |
| **DLSS Super Resolution** | Keeps the rendered viewport smooth while you orbit, by rebuilding the full view from a smaller image. | GeForce RTX (20 series or newer) | Yes |
| **DLSS 5 Neural Rendering** | Relights the finished render with an AI model, so skin and materials respond to light more like a photograph. | GeForce RTX 50 series | No. It needs a separate free download ([step 4](#4-dlss-5-neural-rendering)) |

Windows downloads after version 2.10.0 include CUDA and DLSS. With 2.10.0
or older, download the latest release first.

## 1. Before you start

1. **Check your GPU.** Open Task Manager (`Ctrl+Shift+Esc`), go to
   **Performance**, and look for a **GPU** entry that names an NVIDIA card.
   A laptop may list two GPUs. The NVIDIA one is the one that matters.
2. **Update the NVIDIA driver.** Install the current Game Ready or Studio
   driver from [nvidia.com/drivers](https://www.nvidia.com/en-us/drivers/)
   or the NVIDIA App. Older drivers are the most common reason the GPU
   features don't appear.
3. **Get the viewer.** Download `ReferenceViewer-windows.zip` from the
   [Releases page](https://github.com/mahbodez/Sculpting-Reference-Viewer-3D/releases).
   Right-click it, choose **Extract All**, and open `ReferenceViewer.exe`.
   If Windows SmartScreen warns about an unrecognised app, choose
   **More info → Run anyway**.

The program is a single file that unpacks itself each time it starts, so
it takes a few seconds to open.

## 2. Render on the GPU (CUDA)

1. Open a model.
2. In the **Render** panel, open **Method** and set **Render device** to
   **GPU (NVIDIA CUDA)**. The denoiser has its own device setting.

   <img src="images/cuda.png" width="396" alt="Method with GPU (NVIDIA CUDA) selected as the render device">

3. Press **Shift+F12** to start the rendered viewport.

**The first GPU render takes about half a minute.** During that time the
viewer compiles its rendering code for your GPU. The result is saved in
`%LOCALAPPDATA%\refview`, so later renders start in about a second. After
you update the viewer, it compiles once more.

To check that it's working, look at the caption along the bottom edge of
the viewport. It names the device that traces the rays, for example
**GPU (NVIDIA GeForce RTX 5070 Laptop GPU)**.

<img src="images/gpu-preview.png" width="878" alt="Live preview reporting GPU (NVIDIA GeForce RTX 5070 Laptop GPU), 47 of 256 samples per pixel and DLSS Super Resolution">

Final renders (**F12**) use the same device. If the GPU can't be used,
the render stops with a message that says why. Choose **CPU** to keep
working while you fix it (see [Troubleshooting](#troubleshooting)).

## 3. DLSS Super Resolution (smoother preview)

DLSS makes orbiting smoother. While you move the view, it traces a small
image and rebuilds the full view from it. It works whether the GPU or
the CPU traces the rays, but it needs an RTX GPU.

1. In the **Render** panel, open **Rendered Viewport** and tick
   **DLSS Super Resolution**.

   <img src="images/dlss.png" width="396" alt="Rendered Viewport with DLSS Super Resolution enabled in orange and While moving at 0.25 × view">

2. Press **Shift+F12**. The far right of the caption reads
   **DLSS Super Resolution** while it's active.
3. Orbit the model, then pause. The detail sharpens as the preview
   settles.

The viewer remembers this choice in your session. DLSS only affects the
preview: **F12** still renders at your chosen output size. If DLSS can't
start, the caption says why and the ordinary preview takes over. To try
again, untick DLSS and tick it again.

## 4. DLSS 5 Neural Rendering

Neural Rendering needs a **GeForce RTX 50 series** GPU. It uses the
Neuroframe Engine, which isn't part of the viewer download. The engine
comes with Merserk's free Visual Enhancer, so you get it from there.

**Get the engine**

1. Open the [Visual Enhancer releases](https://github.com/Merserk/dlss5-visual-enhancer/releases/latest)
   and download the latest `Visual.Enhancer.v….zip`. It's large (about
   700 MB), but the viewer needs only a few files from it. If you prefer,
   install it with `VisualEnhancerSetup-….exe` instead.
2. Extract the zip to a folder that will stay put, such as
   `C:\Tools\Visual Enhancer`. To keep only what the viewer uses, copy
   the `bin\runtime\dlssnr` folder somewhere else instead. It holds
   three DLLs and two licence files.

**Point the viewer at it**

3. In the viewer, choose **Settings → Preferences** (`Ctrl+,`) and open
   **Folders**.
4. Next to **Neural engine**, click **Browse...** and pick the folder from
   step 2. The Visual Enhancer folder, its `bin` or `bin\runtime` folder,
   and the `dlssnr` folder itself all work. Close Preferences.

**Turn it on**

5. In the **Render** panel, open **Neural Rendering**. The line at the
   bottom should read
   *✓ DLSS 5 Neural Rendering (Neuroframe Engine (model 1.4.0))*, and
   once it has run it also names your GPU. If something is missing, the
   line starts with ✗ and says what.
6. Tick **Enhance the render** and press **F12**. The Render window gets a
   **Neural** pass that shows the relit picture. Changing a colour or
   Neural Rendering slider makes it again a moment after you let go.
7. To relight the live view as well, tick
   **Enhance the rendered viewport** and press **Shift+F12**.

**The controls**

- **Style**: Default, Natural (closest to a photograph) or Cinematic
  (graded and more dramatic).
- **Intensity** (0 to 2): how far the picture moves towards the model's
  version. Values above 1 push it further.
- **Passes**: runs the model again over its own result. Each pass goes
  further and takes as long as the first.
- **Local tone**, **Local structure** and **Skin structure** (0 to 1): the
  contrast of light and shade, fine surface detail, and the pores and
  fine lines the model adds to skin.
- **Automatic mask**: lets the model decide where to work.
- **Mask**: keeps the change to the model and leaves the background as
  rendered. **Mask feather** softens the edge.

The engine has to match this version of the viewer, which speaks the
engine's ABI 11 (model 1.4.0). If the status line says the engine
"speaks ABI …; this version of refview needs ABI 11", download the
Visual Enhancer release that matches, or update the viewer.

If you later pick a different engine folder, restart the viewer.

## Troubleshooting

| What you see | What to do |
| --- | --- |
| The render stops with **CUDA rendering unavailable** | Update the NVIDIA driver and restart the viewer. On a laptop, make sure Windows lets the viewer use the NVIDIA GPU: open **Settings → System → Display → Graphics**, add `ReferenceViewer.exe`, and choose **High performance**. Choose **CPU** to keep working meanwhile. |
| The first GPU render seems stuck | The first render compiles for about half a minute, and again after an update. If it takes much longer, check that the caption names your GPU. |
| The caption says **DLSS unavailable** | DLSS needs an RTX GPU and a current driver. Update the driver, restart the viewer, then untick and tick **DLSS Super Resolution**. |
| Neural Rendering says **no engine found** | Set **Preferences → Folders → Neural engine** to the folder holding `neuroframe_engine_neural_rendering.dll`, `neuroframe_caller.dll` and `nvngx_dlssnr.dll` (or a folder above it, as in step 4). |
| Neural Rendering says **… speaks ABI …** | The engine and the viewer are different versions. Use the Visual Enhancer release that matches, as described at the end of step 4. |
| Neural Rendering says **stopped after …; restart refview** | The engine hung or crashed, so the viewer stopped using it to protect the driver. Restart the viewer. If it happens every time, update the driver. |
| Orbiting still feels slow | Check that the caption names your GPU. In **Rendered Viewport**, lower **While moving** below 0.20. Large meshes and high display resolutions also slow the preview. |

## Running from source

You'll need 64-bit Windows, [Git](https://git-scm.com/downloads/win),
[64-bit Python 3.11](https://www.python.org/downloads/windows/) and a current
NVIDIA driver. The `gpu` extra installs CUDA path tracing:

```bat
git clone --depth 1 https://github.com/mahbodez/Sculpting-Reference-Viewer-3D.git refview
cd refview
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -e ".[gpu]"
.venv\Scripts\python.exe -c "from numba import cuda; print(cuda.is_available())"
.venv\Scripts\python.exe run.py
```

The last check should print `True`.

DLSS Super Resolution also needs its bridge DLL, built once with the
[Visual Studio Build Tools](https://visualstudio.microsoft.com/downloads/)
(**Desktop development with C++**, with the MSVC x64 tools and a Windows
SDK). From **x64 Native Tools Command Prompt for VS**, in the project
folder:

```bat
git clone --filter=blob:none --no-checkout https://github.com/NVIDIA/DLSS.git ..\refview-dlss-sdk
git -C ..\refview-dlss-sdk sparse-checkout set include lib/Windows_x86_64
git -C ..\refview-dlss-sdk checkout 9981c6350dc58c0ce21f024fd65e31e851c31689
tools\build_dlss.cmd ..\refview-dlss-sdk
dir resources\dlss
```

Look for `refview_dlss.dll`, `nvngx_dlss.dll` and `LICENSE-NVIDIA-DLSS.txt`.
The release workflow runs the same steps, which is how the Windows
download includes them.

For Neural Rendering from source, either set **Preferences → Folders →
Neural engine** as in [step 4](#4-dlss-5-neural-rendering), or copy the
five files from Visual Enhancer's `bin\runtime\dlssnr` into
`resources\dlssnr`. A release build bundles that folder if it is present.
