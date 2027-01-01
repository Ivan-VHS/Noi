import ctypes
import os
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
libdir = root / "zig-out" / "lib"
if sys.platform == "win32":
    candidates = [libdir / "ivhs_noi_zig.dll"]
elif sys.platform == "darwin":
    candidates = [libdir / "libivhs_noi_zig.dylib"]
else:
    candidates = [libdir / "libivhs_noi_zig.so"]

library_path = next((path for path in candidates if path.exists()), None)
if library_path is None:
    raise SystemExit(f"Zig shared library was not built under {libdir}")

library = ctypes.CDLL(str(library_path))
library.ivhs_noi_zig_abi_version.argtypes = []
library.ivhs_noi_zig_abi_version.restype = ctypes.c_uint32
library.ivhs_noi_frame_bytes.argtypes = [
    ctypes.c_uint32, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_uint32,
    ctypes.c_uint64, ctypes.POINTER(ctypes.c_uint64)
]
library.ivhs_noi_frame_bytes.restype = ctypes.c_uint8

assert library.ivhs_noi_zig_abi_version() == 1
result = ctypes.c_uint64()
status = library.ivhs_noi_frame_bytes(1920, 1080, 2048, 4, 16 * 1024 * 1024, ctypes.byref(result))
assert status == 0 and result.value == 8_847_360
assert library.ivhs_noi_frame_bytes(1920, 1080, 1280, 4, 100_000_000, ctypes.byref(result)) == 2
assert library.ivhs_noi_frame_bytes(1920, 1080, 1920, 4, 1024, ctypes.byref(result)) == 3
import os
os.environ["NOI_USE_ZIG_FRAME_LAYOUT"] = "1"
sys.path.insert(0, str(root.parent))
from ffmpeg_player import _validate_viewport_dimensions

assert _validate_viewport_dimensions(1920, 1080) == (1920, 1080)
bounded = _validate_viewport_dimensions(30000, 20000)
assert bounded[0] >= 320 and bounded[1] >= 180
assert bounded[0] * bounded[1] * 4 <= 256 * 1024 * 1024
print("Noi Zig ctypes + FFplay viewport host integration: OK")
