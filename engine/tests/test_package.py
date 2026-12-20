"""Check that the engine package can be imported."""

import easywork


def test_package_has_a_version() -> None:
    assert easywork.__version__ == "0.1.0"
