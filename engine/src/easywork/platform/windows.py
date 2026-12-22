"""Windows input injection. Constructing this adapter does not inject input."""

import ctypes
from collections.abc import Callable
from ctypes import wintypes
from typing import Any

from easywork.platform.base import Button


class MouseInput(ctypes.Structure):
    _fields_ = [("dx", wintypes.LONG), ("dy", wintypes.LONG),
                ("mouseData", wintypes.DWORD), ("dwFlags", wintypes.DWORD),
                ("time", wintypes.DWORD), ("dwExtraInfo", ctypes.c_size_t)]


class KeyboardInput(ctypes.Structure):
    _fields_ = [("wVk", wintypes.WORD), ("wScan", wintypes.WORD),
                ("dwFlags", wintypes.DWORD), ("time", wintypes.DWORD),
                ("dwExtraInfo", ctypes.c_size_t)]


class HardwareInput(ctypes.Structure):
    _fields_ = [("uMsg", wintypes.DWORD), ("wParamL", wintypes.WORD),
                ("wParamH", wintypes.WORD)]


class InputData(ctypes.Union):
    _fields_ = [("mi", MouseInput), ("ki", KeyboardInput), ("hi", HardwareInput)]


class Input(ctypes.Structure):
    _anonymous_ = ("data",)
    _fields_ = [("type", wintypes.DWORD), ("data", InputData)]


class WindowsInjector:
    def __init__(self, send: Callable[[Input], bool] | None = None) -> None:
        self._send = send or self._send_input

    @staticmethod
    def _send_input(event: Input) -> bool:
        user32: Any = ctypes.WinDLL("user32", use_last_error=True)
        user32.SendInput.argtypes = (wintypes.UINT, ctypes.POINTER(Input), ctypes.c_int)
        user32.SendInput.restype = wintypes.UINT
        return bool(user32.SendInput(1, ctypes.byref(event), ctypes.sizeof(Input)))

    def _emit(self, event: Input) -> None:
        if not self._send(event):
            raise OSError("SendInput failed; Windows may have blocked input")

    def move_abs(self, x_norm: int, y_norm: int) -> None:
        if not 0 <= x_norm <= 65535 or not 0 <= y_norm <= 65535:
            raise ValueError("coordinates must be in the range 0 to 65535")
        self._emit(Input(type=0, mi=MouseInput(x_norm, y_norm, 0, 0xC001, 0, 0)))

    def button(self, which: Button, down: bool) -> None:
        flags = {"left": (0x2, 0x4), "right": (0x8, 0x10), "middle": (0x20, 0x40)}
        self._emit(Input(type=0, mi=MouseInput(0, 0, 0, flags[which][not down], 0, 0)))

    def wheel(self, dy: int, dx: int = 0) -> None:
        if dy:
            self._emit(Input(type=0, mi=MouseInput(0, 0, dy, 0x800, 0, 0)))
        if dx:
            self._emit(Input(type=0, mi=MouseInput(0, 0, dx, 0x1000, 0, 0)))

    def media_play_pause(self) -> None:
        self._emit(Input(type=1, ki=KeyboardInput(0xB3, 0, 0, 0, 0)))
        self._emit(Input(type=1, ki=KeyboardInput(0xB3, 0, 0x2, 0, 0)))
