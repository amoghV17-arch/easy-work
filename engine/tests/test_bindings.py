from easywork.bindings import BindingEngine
from easywork.platform.fake import FakeInjector


def test_open_palm_action_fires_once_per_entry() -> None:
    injector = FakeInjector()
    bindings = BindingEngine(injector)
    assert not bindings.update_open_palm(False)
    assert bindings.update_open_palm(True)
    assert not bindings.update_open_palm(True)
    bindings.update_open_palm(False)
    assert bindings.update_open_palm(True)
    assert injector.events == [("media.play_pause",), ("media.play_pause",)]
