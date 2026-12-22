"""Minimal discrete trigger path, separate from pointer processing."""

from easywork.actions import ActionRegistry
from easywork.platform.base import InputInjector


class BindingEngine:
    def __init__(self, injector: InputInjector) -> None:
        self._actions = ActionRegistry(injector)
        self._open = False

    def update_open_palm(self, is_open: bool) -> bool:
        """Fire once on entry, not on every frame while the palm is held open."""
        entered = is_open and not self._open
        self._open = is_open
        if entered:
            self._actions.execute("media.play_pause")
        return entered

    def reset(self) -> None:
        self._open = False

    def on_trigger(self, trigger: str) -> bool:
        if trigger != "hand.pose.open_palm":
            return False
        self._actions.execute("media.play_pause")
        return True
