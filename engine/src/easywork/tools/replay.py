"""Replay a landmark JSONL session without opening a camera."""

import argparse
from pathlib import Path

from easywork.bindings import BindingEngine
from easywork.core.clock import FakeClock
from easywork.features import compute_features
from easywork.platform.fake import FakeInjector
from easywork.recognition import OpenPalmRecognizer
from easywork.replay import replay


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    count = 0
    invalid = 0
    injector = FakeInjector()
    bindings = BindingEngine(injector)
    recognizer = OpenPalmRecognizer()
    with args.file.open(encoding="utf-8") as stream:
        for observation in replay(stream, FakeClock()):
            try:
                features = compute_features(observation)
            except ValueError:
                invalid += 1
                recognizer.reset()
            else:
                if recognizer.update(features):
                    bindings.on_trigger("hand.pose.open_palm")
            count += 1
    print(f"Replayed {count} observations; {invalid} had invalid hand geometry; "
          f"{len(injector.events)} actions sent to fake input.")


if __name__ == "__main__":
    main()
