from io import StringIO

from easywork.ipc.models import HelloResult, Response
from easywork.ipc.server import serve


def test_protocol_replies_to_valid_and_invalid_requests() -> None:
    input_stream = StringIO(
        '{"v":1,"type":"req","id":"a","method":"engine.hello","params":{}}\n'
        '{"v":1,"type":"req","id":"b","method":"unknown","params":{}}\n'
        '{"v":2,"type":"req","id":"c","method":"engine.hello","params":{}}\n'
    )
    output = StringIO()
    serve(input_stream, output, {"engine.hello": lambda _: {
        "protocol": 1, "version": "0.1.0", "capabilities": [],
    }})
    replies = [Response.model_validate_json(line) for line in output.getvalue().splitlines()]
    assert replies[0].id == "a"
    assert HelloResult.model_validate(replies[0].result).protocol == 1
    assert replies[1].error and replies[1].error.code == "unknown_method"
    assert replies[2].error and replies[2].error.code == "invalid_request"
