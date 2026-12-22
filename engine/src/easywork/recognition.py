"""A deliberately small open-palm recognizer for the M2 pipeline."""

from easywork.features import HandFeatures


class OpenPalmRecognizer:
    def __init__(self, min_frames: int = 3, extension_threshold: float = 1.25) -> None:
        if min_frames < 1:
            raise ValueError("min_frames must be positive")
        self._min_frames = min_frames
        self._threshold = extension_threshold
        self._frames = 0
        self._active = False

    def update(self, features: HandFeatures | None) -> bool:
        """Return true only on the first confirmed frame of an open palm."""
        open_hand = features is not None and all(
            value >= self._threshold for value in features.finger_extensions[1:]
        )
        if not open_hand:
            self.reset()
            return False
        self._frames += 1
        if self._frames >= self._min_frames and not self._active:
            self._active = True
            return True
        return False

    def reset(self) -> None:
        self._frames = 0
        self._active = False
