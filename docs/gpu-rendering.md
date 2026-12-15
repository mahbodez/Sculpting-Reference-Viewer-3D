# GPU rendering and DLSS on Windows

If you want faster final renders, start with **CUDA**. It lets your NVIDIA
GPU trace rays for both the preview and the finished image. If that's all
you need, finish step 1 and skip to [launching the viewer](#3-launch-and-verify).

If the view lags when you turn a model, try **DLSS Super Resolution** too.
It uses an RTX GPU to fill in the preview from a smaller image. You can
use it even if the CPU traces the rays.

The Windows download for 2.10.0 leaves out both options. These steps set
up a separate copy of the viewer, so you can keep your existing installation.

## 1. Set up the viewer and CUDA

On 64-bit Windows, install [Git](https://git-scm.com/downloads/win) and
[64-bit Python 3.11](https://www.python.org/downloads/windows/) with the
Python launcher. You'll also need an [NVIDIA driver](https://www.nvidia.com/en-us/drivers/)
that supports CUDA 12.

Open Command Prompt in the folder where you want to keep the project.
Run `nvidia-smi` first. If your GPU appears in the list, continue with
the remaining commands.

**Using DLSS with CPU tracing?** Replace `".[gpu]"` with `.` on the
install line and skip the last command.

```bat
nvidia-smi
git clone --branch v2.10.0 --depth 1 https://github.com/mahbodez/Sculpting-Reference-Viewer-3D.git refview
cd refview
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -e ".[gpu]"
.venv\Scripts\python.exe -c "from numba import cuda; print(cuda.is_available())"
```

The last command checks whether Python can use CUDA. If it prints
`True`, you're ready to render on the GPU. If it prints `False`,
see [Troubleshooting](#troubleshooting).

## 2. Build DLSS Super Resolution (optional)

For this step you'll need an NVIDIA RTX GPU and a C++ compiler. The
standalone Visual Studio Build Tools will do. In Visual Studio Installer,
choose **Desktop development with C++** and make sure the MSVC x64 tools
and a Windows SDK are selected.

Open **x64 Native Tools Command Prompt for VS** from the Start menu.
Change back to the project folder with `cd /d C:\path\to\refview`,
using the path on your machine. The commands below put the tested
[NVIDIA SDK](https://github.com/NVIDIA/DLSS) revision next to the project
and build the DLL that connects the viewer to DLSS.

```bat
git clone --filter=blob:none --no-checkout https://github.com/NVIDIA/DLSS.git ..\refview-dlss-sdk
git -C ..\refview-dlss-sdk sparse-checkout set include lib/Windows_x86_64
git -C ..\refview-dlss-sdk checkout 9981c6350dc58c0ce21f024fd65e31e851c31689
tools\build_dlss.cmd ..\refview-dlss-sdk
dir resources\dlss
```

Look for `refview_dlss.dll`, `nvngx_dlss.dll` and `LICENSE-NVIDIA-DLSS.txt`.
You only need to build once for this version.

## 3. Launch and verify

Launch this copy from the `refview` folder. Your usual desktop shortcut
will still open the standalone version.

```bat
.venv\Scripts\python.exe run.py
```

1. Open a model. If you installed CUDA, choose **Render → Method →
   Render device → GPU (NVIDIA CUDA)**. The denoiser has its own device setting.

   <img src="images/cuda.png" width="396" alt="Method with GPU (NVIDIA CUDA) selected as the render device">

2. If you built the DLL, tick **Render → Rendered Viewport → DLSS Super Resolution**.
   You can leave **DLSS 5 Neural Rendering** off. That control relights the image.

   <img src="images/dlss.png" width="396" alt="Rendered Viewport with DLSS Super Resolution enabled in orange and While moving at 0.25 × view">

3. Press **Shift+F12** and give the first render a little time. Compiling
   the kernels can take tens of seconds. The caption shows the device
   tracing the rays and says **DLSS Super Resolution** when it's active.

   <img src="images/gpu-preview.png" width="878" alt="Live preview reporting GPU (NVIDIA GeForce RTX 5070 Laptop GPU), 47 of 256 samples per pixel and DLSS Super Resolution">

   Look along the bottom edge. In this example, **GPU** and the card name
   appear on the left of the caption. **DLSS Super Resolution** appears at
   the far right. The sample count changes as the preview clears.

4. Orbit the model, then pause. You should see the detail sharpen as the
   preview settles. Press **F12** for a final render at your chosen output
   resolution. It uses the same tracing device and skips DLSS upscaling.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Python cannot find CUDA or the check prints `False` | Check the driver with `nvidia-smi`. Repeat the GPU install with the same `.venv\Scripts\python.exe` used to launch the viewer. Choose CPU while troubleshooting. |
| The build cannot find `cl` or `d3d11.lib` | Verify the C++ workload and Windows SDK, then reopen the x64 Native Tools prompt. |
| The caption says **DLSS unavailable** | Check both DLLs in `resources\dlss`, update the RTX driver and relaunch the source copy. Toggle DLSS off and on to retry. The ordinary preview remains available. |
| Motion still feels slow | Verify the GPU name in the caption. Lower **While moving** in **Rendered Viewport** below 0.20. Larger meshes, complex materials and high display resolutions can reduce the frame rate. |
