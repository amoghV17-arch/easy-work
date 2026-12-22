"""Stable error codes exposed at the process boundary."""

from enum import StrEnum


class ErrorCode(StrEnum):
    INVALID_REQUEST = "invalid_request"
    UNKNOWN_METHOD = "unknown_method"
    OPERATION_FAILED = "operation_failed"
