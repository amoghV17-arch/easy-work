import pytest

from easywork.platform.windows import Input, WindowsInjector


def test_input_events_are_built_without_injection() -> None:
    events: list[tuple[int, int, int]] = []

    def send(event: Input) -> bool:
        if event.type == 0:
            events.append((event.type, event.mi.dwFlags, event.mi.mouseData))
        else:
            events.append((event.type, event.ki.dwFlags, event.ki.wVk))
        return True

    injector = WindowsInjector(send)
    injector.move_abs(0, 65535)
    injector.button("left", True)
    injector.button("left", False)
    injector.media_play_pause()
    assert events == [(0, 0xC001, 0), (0, 2, 0), (0, 4, 0), (1, 0, 0xB3), (1, 2, 0xB3)]
    with pytest.raises(ValueError):
        injector.move_abs(-1, 0)


def test_failed_send_is_reported() -> None:
    injector = WindowsInjector(lambda _: False)
    with pytest.raises(OSError, match="SendInput failed"):
        injector.button("right", True)
