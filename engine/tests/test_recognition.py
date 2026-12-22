import pytest

from easywork.actions import ActionRegistry
from easywork.bindings import BindingEngine
from easywork.features import HandFeatures
from easywork.platform.fake import FakeInjector
from easywork.recognition import OpenPalmRecognizer


def test_open_palm_to_registered_action() -> None:
    recognizer = OpenPalmRecognizer(min_frames=2)
    injector = FakeInjector()
    actions = ActionRegistry(injector)
    bindings = BindingEngine(injector)
    open_hand = HandFeatures(1, (1, 1, 1), (1, 1.5, 1.5, 1.5, 1.5))
    for features in (open_hand, open_hand, open_hand, None, open_hand, open_hand):
        if recognizer.update(features):
            assert bindings.on_trigger("hand.pose.open_palm")
    assert not bindings.on_trigger("hand.pose.unknown")
    assert injector.events == [("media.play_pause",), ("media.play_pause",)]
    with pytest.raises(ValueError, match="unknown action"):
        actions.execute("shell.execute")
