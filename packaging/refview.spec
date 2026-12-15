# PyInstaller spec for the self-contained desktop releases.

import contextlib
import importlib.util
from pathlib import Path
import sys

from PyInstaller.utils.hooks import (
    collect_data_files, collect_dynamic_libs, collect_submodules, copy_metadata,
)


project_root = Path(SPECPATH).parent
# Windows wants a multi-resolution .ico for the Explorer and taskbar icon; the
# other platforms take the PNG straight.
images = project_root / "resources" / "images"
icon = str(images / ("icon.ico" if sys.platform == "win32" else "icon-large.png"))
hiddenimports = collect_submodules("OpenGL")
# The path tracer is imported lazily, from inside functions, so that numba is
# not loaded at startup; name every module of it rather than trust the scan.
# (From the checkout, so a build works without the package installed.)
sys.path.insert(0, str(project_root / "src"))
hiddenimports += collect_submodules("refview.trace")
# Intel Open Image Denoise finds Dr.Jit's thread pool beside the drjit
# package without importing it, and checks both versions through their
# metadata, so the package and both sets of metadata have to be there.  Its
# extension is a nanobind "split mode" one, whose backend is a package of its
# own that loads the compiled part lazily.
hiddenimports += ["mitsuba_oidn", "drjit"] + collect_submodules("nanobind_backend")
datas = [(str(project_root / "resources"), "resources")]
datas += copy_metadata("mitsuba-oidn") + copy_metadata("drjit")
datas.append((str(project_root / "pyproject.toml"), "."))
# The GLSL is read from beside the renderer's modules, so it goes where they do.
datas.append((str(project_root / "src" / "refview" / "render" / "glsl"), "refview/render/glsl"))

# Conda builds keep CPython's support DLLs in Library/bin, where PyInstaller's
# dependency scan does not look; without ffi-8.dll the frozen app cannot import
# _ctypes. A python.org build has no such directory, so this is a no-op there.
binaries = []
conda_bin = Path(sys.prefix) / "Library" / "bin"
if conda_bin.is_dir():
    for name in ("ffi-8.dll", "libffi-8.dll", "libbz2.dll", "liblzma.dll", "libexpat.dll"):
        dll = conda_bin / name
        if dll.is_file():
            binaries.append((str(dll), "."))

# OIDN loads its CPU and CUDA device modules from the folder its core library
# is in, and the thread pool from drjit's, so each keeps its own folder.
binaries += collect_dynamic_libs("mitsuba_oidn") + collect_dynamic_libs("drjit")
binaries += collect_dynamic_libs("nanobind_backend")

# CUDA path tracing, when the build has the gpu extra (the Windows release
# does).  numba-cuda compiles the kernels with NVVM and libdevice and links
# them with nvJitLink; cuda.bindings opens NVRTC and the CUDA runtime too.
# cuda.pathfinder finds each by its wheel layout (nvidia/<package>/bin) under
# a site-packages folder, and a frozen build's unpacked folder is one, so the
# libraries keep that layout.  Only the six files a render loads are taken:
# the wheels' headers, import libraries, ptxas and the second NVRTC build
# would add some 200 MB and are never used.  The driver itself (nvcuda.dll)
# is the user's.
def modules_in(folder, root, skip=()):
    """Every module under ``folder``, named from its files relative to ``root``.

    For packages collect_submodules does not walk: one under a folder with no
    __init__.py, or one that picks a build at import time.
    """
    names = []
    for source in sorted(Path(folder).rglob("*")):
        if source.suffix not in (".py", ".pyd"):
            continue
        parts = source.relative_to(root).parts
        parts = parts[:-1] + (source.name.split(".", 1)[0],)
        if parts[-1] == "__init__":
            parts = parts[:-1]
        if not any(part in skip for part in parts):
            names.append(".".join(parts))
    return names


runtime_hooks = []
if importlib.util.find_spec("numba_cuda") is not None:
    from importlib.metadata import version

    numba_cuda_root = Path(importlib.util.find_spec("numba_cuda").submodule_search_locations[0])
    site_packages = numba_cuda_root.parent
    # numba-cuda's code lives in numba_cuda/numba/cuda and is imported as
    # numba.cuda through an import redirector that a .pth file installs.  A
    # frozen build runs no .pth files, so a runtime hook installs it.
    runtime_hooks.append(str(project_root / "packaging" / "pyi_rth_numba_cuda.py"))
    hiddenimports.append("_numba_cuda_redirector")
    hiddenimports += modules_in(numba_cuda_root / "numba" / "cuda", site_packages, skip=("tests",))
    # cuda.pathfinder runs one module only in a child process, where the
    # analysis cannot see it, and collect_submodules finds none of its modules.
    hiddenimports += collect_submodules("cuda.bindings")
    hiddenimports += modules_in(site_packages / "cuda" / "pathfinder", site_packages)
    # cuda.core carries a build per CUDA major (cu12, cu13) and imports the one
    # matching cuda-bindings; only that one is taken.
    bindings_major = version("cuda-bindings").split(".")[0]
    other_builds = tuple(f"cu{major}" for major in (12, 13) if str(major) != bindings_major)
    hiddenimports += modules_in(site_packages / "cuda" / "core", site_packages, skip=other_builds)
    datas += collect_data_files("numba_cuda", excludes=["**/tests/**"])
    # numba-cuda finds libdevice by the nvcc wheel's metadata, and the CUDA
    # runtime's headers by their wheel layout; without them cuda.pathfinder
    # falls back to probing the system in a child process.
    for distribution in ("numba-cuda", "cuda-bindings", "cuda-pathfinder", "cuda-core",
                         "nvidia-cuda-nvcc-cu12", "nvidia-cuda-nvrtc-cu12",
                         "nvidia-cuda-runtime-cu12", "nvidia-nvjitlink-cu12"):
        with contextlib.suppress(Exception):
            datas += copy_metadata(distribution)
    # Their compiled modules need a C++ runtime that delvewheel renamed and put
    # in a "<distribution>.libs" folder beside the package, which each
    # package's __init__ adds to the DLL search path: keep the folders there.
    for libs in ("numba_cuda.libs", "cuda_bindings.libs", "cuda_core.libs"):
        for dll in (site_packages / libs).glob("*.dll"):
            binaries.append((str(dll), libs))
    nvidia = Path(importlib.util.find_spec("nvidia").submodule_search_locations[0])
    for relative in (
        "cuda_nvcc/nvvm/bin/nvvm64_40_0.dll",
        "cuda_nvrtc/bin/nvrtc64_120_0.dll",
        "cuda_nvrtc/bin/nvrtc-builtins64_129.dll",
        "nvjitlink/bin/nvJitLink_120_0.dll",
        "cuda_runtime/bin/cudart64_12.dll",
    ):
        binaries.append((str(nvidia / relative), str(Path("nvidia", relative).parent)))
    libdevice = "cuda_nvcc/nvvm/libdevice/libdevice.10.bc"
    datas.append((str(nvidia / libdevice), str(Path("nvidia", libdevice).parent)))
    datas.append((str(nvidia / "cuda_runtime" / "include"), "nvidia/cuda_runtime/include"))

# UPX must leave alone what it breaks or only slows down: LLVM (which
# llvmlite loads and patches at runtime), the MSVC runtime, the denoiser's
# libraries, the CUDA one of which is most of the download and does not
# shrink, and the CUDA compilers and NVIDIA's runtimes, likewise.
upx_exclude = [
    "*llvmlite*", "vcruntime140*.dll", "msvcp140*.dll",
    "*mitsuba_oidn*", "*drjit*", "*nanothread*", "*nb_backend*",
    "nvvm64*.dll", "nvrtc*.dll", "nvJitLink*.dll", "cudart64*.dll",
    "nvngx_*.dll", "refview_dlss.dll", "neuroframe_*.dll",
]

a = Analysis(
    [str(project_root / "run.py")],
    pathex=[str(project_root / "src")],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=runtime_hooks,
    excludes=[],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="ReferenceViewer",
    icon=icon,
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=upx_exclude,
    console=False,
)

if sys.platform == "darwin":
    # What Finder may hand the bundle: the model formats, a saved session and
    # the matcap images.  Without these the app is not offered under "Open
    # with", and a file dragged onto it is refused.  The file itself arrives
    # as a QFileOpenEvent, which refview.application.Application handles.
    def document_type(name, extensions, role="Viewer"):
        return {
            "CFBundleTypeName": name,
            "CFBundleTypeExtensions": list(extensions),
            "CFBundleTypeRole": role,
            "LSHandlerRank": "Alternate",
        }

    app = BUNDLE(
        exe,
        name="Reference Viewer.app",
        icon=icon,
        bundle_identifier="com.refview.referenceviewer",
        info_plist={
            "CFBundleDocumentTypes": [
                document_type("Wavefront OBJ model", ["obj"]),
                document_type("STL model", ["stl"]),
                document_type("glTF model", ["glb", "gltf"]),
                document_type("Reference Viewer session", ["json"], role="Editor"),
                document_type("Matcap image", ["png", "jpg", "jpeg", "bmp", "tif", "tiff", "webp"]),
            ],
            "NSHighResolutionCapable": True,
        },
    )
