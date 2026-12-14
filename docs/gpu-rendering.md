# GPU rendering and DLSS on Windows

The standard 2.10.0 desktop download omits the optional NVIDIA components.
Use the source copy below and launch it with `run.py` each time. You can
keep the standalone viewer installed.

| What you want | What to install |
| --- | --- |
| Faster path tracing in the viewport and final renders | CUDA support in step 1 |
| A full-size viewport reconstructed from fewer traced pixels | DLSS Super Resolution in step 2 |
| Both on an RTX GPU | Complete both steps |

DLSS Super Resolution affects the preview only. The separate **DLSS 5 Neural
Rendering** controls relight an image and use a different engine. You can
leave them off. The denoiser also has its own device setting.

## 1. Set up the viewer and CUDA

Use 64-bit Windows, [Git](https://git-scm.com/downloads/win), 64-bit
[Python 3.11](https://www.python.org/downloads/windows/) with the Python
launcher, and an NVIDIA GPU with a CUDA 12 compatible
[driver](https://www.nvidia.com/en-us/drivers/). Open Command Prompt in
a writable folder. Run each command separately.

```bat
nvidia-smi
git clone --branch v2.10.0 --depth 1 https://github.com/mahbodez/Sculpting-Reference-Viewer-3D.git refview
cd refview
py -3.11 -m venv .venv
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\python.exe -m pip install -e ".[gpu]"
.venv\Scripts\python.exe -c "from numba import cuda; print(cuda.is_available())"
```

Check that `nvidia-smi` lists your GPU and the final command prints
`True`. The GPU extra installs the CUDA Python dependencies. If you only
want DLSS with CPU tracing, replace `".[gpu]"` with `.` and skip the
CUDA check.

## 2. Build DLSS Super Resolution (optional)

You need an NVIDIA RTX GPU. In Visual Studio Installer, install the
**Desktop development with C++** workload with MSVC x64 tools and a
Windows SDK. The standalone Visual Studio Build Tools are sufficient.

Open **x64 Native Tools Command Prompt for VS** from the Start menu.
Use `cd /d` to return to the `refview` folder created above. These commands
fetch the tested revision of the [NVIDIA SDK](https://github.com/NVIDIA/DLSS)
into a sibling folder and build the viewer's bridge.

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

From the `refview` folder, run this command each time you want to open the viewer.

```bat
.venv\Scripts\python.exe run.py
```

1. Open a model. In **Render → Method → Render device**, select
   **GPU (NVIDIA CUDA)** if you installed CUDA.
2. If you built DLSS, check **Render → Rendered Viewport → DLSS Super Resolution**.
3. Press **Shift+F12**. The first render may take tens of seconds to compile.
   Check the viewport caption for your GPU name and **DLSS Super Resolution**.
   Orbit the model and pause to see the image refine.
4. Press **F12** to test a final render. GPU tracing still applies and DLSS
   leaves your chosen output resolution unchanged.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Python cannot find CUDA or the check prints `False` | Check the driver with `nvidia-smi`. Repeat the GPU install with the same `.venv\Scripts\python.exe` used to launch the viewer. Choose CPU while troubleshooting. |
| The build cannot find `cl` or `d3d11.lib` | Verify the C++ workload and Windows SDK, then reopen the x64 Native Tools prompt. |
| The caption says **DLSS unavailable** | Check both DLLs in `resources\dlss`, update the RTX driver and relaunch the source copy. Toggle DLSS off and on to retry. The ordinary preview remains available. |
| Motion still feels slow | Verify the GPU name in the caption. Lower **While moving** in **Rendered Viewport** below 0.20. Larger meshes, complex materials and high display resolutions can reduce the frame rate. |
