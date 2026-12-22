"""Small explicit action registry; no actions are inferred from strings to execute."""

from collections.abc import Callable

from easywork.platform.base import InputInjector


class ActionRegistry:
    def __init__(self, injector: InputInjector) -> None:
        self._actions: dict[str, Callable[[], None]] = {
            "media.play_pause": injector.media_play_pause,
        }

    def execute(self, action_id: str) -> None:
        action = self._actions.get(action_id)
        if action is None:
            raise ValueError(f"unknown action: {action_id}")
        action()
