"""MediaPipe hand tracking in video mode."""

from pathlib import Path
from typing import Any, cast

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

from easywork.core.clock import Clock
from easywork.core.types import Frame, HandObservation, Landmark
from easywork.tracking.model import verify_model


class MediaPipeTracker:
    def __init__(self, model: Path, lock: Path, clock: Clock) -> None:
        verify_model(model, lock)
        options = vision.HandLandmarkerOptions(
            base_options=python.BaseOptions(model_asset_path=str(model)),
            running_mode=vision.RunningMode.VIDEO,
            num_hands=1,
        )
        self._tracker = vision.HandLandmarker.create_from_options(options)
        self._clock = clock
        self._last_ms = -1

    def process(self, frame: Frame) -> HandObservation | None:
        rgb = cv2.cvtColor(cast(Any, frame.image), cv2.COLOR_BGR2RGB)
        image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        stamp_ms = max(frame.t_grab_ns // 1_000_000, self._last_ms + 1)
        self._last_ms = stamp_ms
        result = self._tracker.detect_for_video(image, stamp_ms)
        done = self._clock.now_ns()
        if not result.hand_landmarks or not result.handedness:
            return None
        category = result.handedness[0][0]
        hand = "left" if category.category_name.lower() == "left" else "right"
        points = tuple(Landmark(p.x, p.y, p.z) for p in result.hand_landmarks[0])
        world = tuple(Landmark(p.x, p.y, p.z) for p in result.hand_world_landmarks[0])
        return HandObservation(frame.seq, frame.t_grab_ns, done, hand, category.score, points, world)

    def close(self) -> None:
        self._tracker.close()
