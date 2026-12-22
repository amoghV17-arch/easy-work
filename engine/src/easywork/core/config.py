"""Validated settings for the M2 capture and tracker path."""

from pydantic import BaseModel, ConfigDict, Field


class CaptureConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    device: int = Field(default=0, ge=0)
    width: int = Field(default=640, gt=0)
    height: int = Field(default=480, gt=0)


class EngineConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    capture: CaptureConfig = Field(default_factory=CaptureConfig)
