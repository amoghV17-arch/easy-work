from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Request(BaseModel):
    model_config = ConfigDict(extra="forbid")
    v: Literal[1]
    type: Literal["req"]
    id: str = Field(min_length=1)
    method: str = Field(min_length=1)
    params: dict[str, object] = Field(default_factory=dict)


class Error(BaseModel):
    code: str
    message: str


class Response(BaseModel):
    v: Literal[1] = 1
    type: Literal["res"] = "res"
    id: str
    ok: bool
    result: dict[str, object] | None = None
    error: Error | None = None


class Event(BaseModel):
    v: Literal[1] = 1
    type: Literal["evt"] = "evt"
    event: str
    data: dict[str, object]


class EmptyParams(BaseModel):
    model_config = ConfigDict(extra="forbid")


class HelloResult(BaseModel):
    protocol: Literal[1]
    version: str
    capabilities: list[str]


class GestureModeResult(BaseModel):
    running: bool


class PreviewResult(BaseModel):
    subscribed: bool


class PreviewFrameData(BaseModel):
    seq: int
    jpeg_base64: str


class CameraInfo(BaseModel):
    name: str
    instance_id: str
    device_class: str


class CameraListResult(BaseModel):
    devices: list[CameraInfo]
    note: str


class LatencySummary(BaseModel):
    tracking_ms: float
    pointer_ms: float
    software_ms: float


class RecognitionDiagnostics(BaseModel):
    enabled: bool
    actions: int
    error: str | None


class DiagnosticsResult(BaseModel):
    running: bool
    error: str | None
    processed_frames: int
    callback_latency_p95: LatencySummary | None
    last_timestamps_ns: tuple[int, int, int] | None
    recognition: RecognitionDiagnostics | None = None
