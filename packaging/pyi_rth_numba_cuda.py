# PyInstaller runtime hook for CUDA path tracing in a frozen build.
#
# 1. cuda.pathfinder, which finds NVIDIA's libraries for numba-cuda, may run
#    one of its own modules in a child process as ``sys.executable -m
#    cuda.pathfinder...``.  Frozen, sys.executable is this application, which
#    would start a second copy of the viewer and hang until the probe times
#    out.  Such a child runs the module it names and exits instead.
# 2. In an installed environment a .pth file imports _numba_cuda_redirector at
#    start-up, which puts a finder in front of sys.meta_path that loads
#    numba.cuda from numba_cuda/numba/cuda.  A frozen build runs no .pth files,
#    so without this hook numba's own, older numba.cuda is found and CUDA
#    rendering fails with "No module named 'numba.cuda.core'".
import importlib.util
import sys

if len(sys.argv) > 2 and sys.argv[1] == "-m" and sys.argv[2].startswith("cuda.pathfinder."):
    import runpy

    module = sys.argv[2]
    sys.argv = [sys.argv[0], *sys.argv[3:]]
    runpy.run_module(module, run_name="__main__", alter_sys=True)
    sys.exit(0)

if importlib.util.find_spec("_numba_cuda_redirector") is not None:
    import _numba_cuda_redirector  # noqa: F401  -- installs the finder
