"""Run discrete recognition away from the tracking and pointer paths."""

from threading import Event, Lock, Thread

from easywork.bindings import BindingEngine
from easywork.capture.mailbox import LatestFrameMailbox
from easywork.core.types import HandObservation
from easywork.features import compute_features
from easywork.platform.base import InputInjector
from easywork.recognition import OpenPalmRecognizer


class RecognitionWorker:
    def __init__(self, injector: InputInjector, min_frames: int = 3) -> None:
        self._mailbox: LatestFrameMailbox[tuple[int, HandObservation]] = LatestFrameMailbox()
        self._recognizer = OpenPalmRecognizer(min_frames=min_frames)
        self._bindings = BindingEngine(injector)
        self._lock = Lock()
        self._enabled = False
        self._generation = 0
        self._stop = Event()
        self._actions = 0
        self._error: str | None = None
        self._thread = Thread(target=self._run, name="recognition", daemon=True)
        self._thread.start()

    def set_enabled(self, enabled: bool) -> None:
        with self._lock:
            self._generation += 1
            self._enabled = enabled
            self._recognizer.reset()

    def submit(self, observation: HandObservation) -> None:
        # Generation validation in the worker discards submissions racing a stop.
        generation = self._generation
        if not self._enabled or self._stop.is_set():
            return
        try:
            self._mailbox.put((generation, observation))
        except RuntimeError:
            pass  # Closing can race with an observation already in flight.

    def _run(self) -> None:
        while not self._stop.is_set():
            item = self._mailbox.take(0.25)
            with self._lock:
                if item is None:
                    self._recognizer.reset()
                    continue
                generation, observation = item
                if not self._enabled or generation != self._generation:
                    continue
                try:
                    features = compute_features(observation)
                    if self._recognizer.update(features) and self._bindings.on_trigger(
                        "hand.pose.open_palm"
                    ):
                        self._actions += 1
                except (ValueError, OSError) as error:
                    self._recognizer.reset()
                    self._error = str(error)

    def diagnostics(self) -> dict[str, object]:
        with self._lock:
            return {"enabled": self._enabled, "actions": self._actions, "error": self._error}

    def close(self) -> None:
        self.set_enabled(False)
        self._stop.set()
        self._mailbox.close()
        self._thread.join(timeout=1)
