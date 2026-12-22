from easywork.platform.base import Button


class FakeInjector:
    def __init__(self) -> None:
        self.events: list[tuple[object, ...]] = []

    def move_abs(self, x_norm: int, y_norm: int) -> None:
        self.events.append(("move", x_norm, y_norm))

    def button(self, which: Button, down: bool) -> None:
        self.events.append(("button", which, down))

    def wheel(self, dy: int, dx: int = 0) -> None:
        self.events.append(("wheel", dy, dx))

    def media_play_pause(self) -> None:
        self.events.append(("media.play_pause",))
