"""Synchronous request/response transport; lifecycle is supplied by the caller."""

from collections.abc import Callable
from typing import IO

from pydantic import ValidationError

from easywork.core.errors import ErrorCode
from easywork.ipc.events import EventWriter
from easywork.ipc.models import Error, Request, Response

Handler = Callable[[dict[str, object]], dict[str, object]]


def serve(
    stdin: IO[str], stdout: IO[str], handlers: dict[str, Handler],
    event_writer: EventWriter | None = None,
) -> None:
    for line in stdin:
        try:
            request = Request.model_validate_json(line)
        except ValidationError:
            response = Response(id="", ok=False, error=Error(
                code=ErrorCode.INVALID_REQUEST, message="Invalid request or protocol version."
            ))
        else:
            handler = handlers.get(request.method)
            if handler is None:
                response = Response(id=request.id, ok=False, error=Error(
                    code=ErrorCode.UNKNOWN_METHOD, message="Unknown method."
                ))
            else:
                try:
                    response = Response(id=request.id, ok=True, result=handler(request.params))
                except (OSError, ValueError, RuntimeError) as error:
                    response = Response(id=request.id, ok=False, error=Error(
                        code=ErrorCode.OPERATION_FAILED, message=str(error)
                    ))
        if event_writer is None:
            stdout.write(response.model_dump_json(exclude_none=True) + "\n")
            stdout.flush()
        else:
            event_writer.response(response)
