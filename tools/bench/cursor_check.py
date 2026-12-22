"""Manual Windows check: briefly move the cursor and return it to its starting point."""

import argparse
import ctypes
import time
from ctypes import wintypes

from easywork.platform.windows import WindowsInjector


def main() -> None:
    argparse.ArgumentParser(description=__doc__).parse_args()
    user32 = ctypes.WinDLL("user32", use_last_error=True)
    user32.SetProcessDpiAwarenessContext.argtypes = (ctypes.c_void_p,)
    user32.SetProcessDpiAwarenessContext.restype = wintypes.BOOL
    user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
    user32.GetCursorPos.argtypes = (ctypes.POINTER(wintypes.POINT),)
    user32.GetCursorPos.restype = wintypes.BOOL
    user32.GetSystemMetrics.argtypes = (ctypes.c_int,)
    user32.GetSystemMetrics.restype = ctypes.c_int
    point = wintypes.POINT()
    if not user32.GetCursorPos(ctypes.byref(point)):
        raise ctypes.WinError(ctypes.get_last_error())
    left, top = user32.GetSystemMetrics(76), user32.GetSystemMetrics(77)
    width, height = user32.GetSystemMetrics(78), user32.GetSystemMetrics(79)
    if width < 2 or height < 2:
        raise RuntimeError("could not determine virtual screen size")
    x = max(0, min(65535, round((point.x - left) * 65535 / (width - 1))))
    y = max(0, min(65535, round((point.y - top) * 65535 / (height - 1))))
    injector = WindowsInjector()
    try:
        injector.move_abs(32768, 32768)
        print("Cursor moved to the center; returning it in two seconds.", flush=True)
        time.sleep(2)
    finally:
        injector.move_abs(x, y)
    print("Cursor returned to its original position.")


if __name__ == "__main__":
    main()
