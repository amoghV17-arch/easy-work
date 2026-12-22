---
milestone: M02
title: Engine core
status: done
created: 2026-12-21
---

# M02 learning log: Engine core

## Latest-frame mailbox
id: latest-frame-mailbox
tags: m2, concurrency

What is it?
A shared slot that keeps the newest item and replaces an older item that has not been read.

What does it do in this project?
It passes camera frames to tracking without building a long queue of stale frames.

How does it work?
A producer puts a frame in the slot. A consumer takes it; a condition coordinates waiting and shutdown.

Why this and not something else?
For live control, an old frame can be less useful than a newer one.

Where to look: engine/src/easywork/capture/mailbox.py

Quick check
Q: What happens if another frame arrives before the first is taken?
A: The new frame replaces it.
Q: What happens when the mailbox closes?
A: Waiting consumers wake up and new puts are rejected.

Sources: https://docs.python.org/3.12/library/threading.html#condition-objects

## Producer and consumer
id: producer-and-consumer
tags: m2, concurrency

What is it?
A producer creates items and a consumer processes them, often on separate threads.

What does it do in this project?
Camera capture produces frames while the tracking worker consumes recent frames.

How does it work?
The threads exchange frames through the mailbox instead of calling each other for every frame.

Why this and not something else?
Capture can keep fetching fresh frames while inference is busy.

Where to look: engine/src/easywork/capture/opencv.py

Quick check
Q: Which part produces frames?
A: The camera capture worker.
Q: Which part consumes them?
A: The tracking pipeline.

Sources: https://docs.python.org/3.12/library/threading.html

## Dataclass
id: dataclass
tags: m2, python

What is it?
A dataclass is a Python class for which the decorator can generate methods such as initialization.

What does it do in this project?
It holds values such as frames, landmarks and observations.

How does it work?
Fields are declared with type annotations and the decorator builds common methods.

Why this and not something else?
Named fields make the internal data explicit without hand-writing each initializer.

Where to look: engine/src/easywork/core/types.py

Quick check
Q: What data can a Landmark hold?
A: Its x, y and z coordinates.
Q: What creates the initializer?
A: The dataclass decorator.

Sources: https://docs.python.org/3.12/library/dataclasses.html

## Typing Protocol
id: typing-protocol
tags: m2, python

What is it?
A Protocol describes methods an object must provide for static type checking.

What does it do in this project?
It describes a frame source, tracker and input adapter so tests can provide fakes.

How does it work?
An object with the required method signatures can satisfy a protocol without inheriting from it.

Why this and not something else?
The engine can depend on behavior instead of a particular camera or Windows implementation.

Where to look: engine/src/easywork/pipeline.py

Quick check
Q: Does a fake need to inherit from the protocol?
A: No, its interface needs to match.
Q: Does a type hint itself enforce every call at runtime?
A: No, type checkers use the annotation.

Sources: https://docs.python.org/3.12/library/typing.html#typing.Protocol

## Pydantic
id: pydantic
tags: m2, validation

What is it?
Pydantic is a Python library for validating structured data using models.

What does it do in this project?
It validates protocol messages and engine settings and supplies JSON schemas.

How does it work?
A model declares fields and constraints; validation checks incoming data against them.

Why this and not something else?
One model definition can support both validation and schema generation.

Where to look: engine/src/easywork/ipc/models.py

Quick check
Q: What happens to a request with an unsupported protocol version?
A: The request model rejects it.
Q: Where are schemas generated from?
A: The Pydantic models.

Sources: https://pydantic.dev/docs/validation/latest/concepts/models/

## JSON Schema
id: json-schema
tags: m2, protocol

What is it?
JSON Schema describes the structure and constraints of JSON data.

What does it do in this project?
Generated schemas describe protocol envelopes and method results. A test checks messages with jsonschema.

How does it work?
A schema names properties, their types and other constraints; validators can check JSON against it.

Why this and not something else?
It gives other tools a machine-readable description of the protocol.

Where to look: contracts/schema/Request.json

Quick check
Q: Is a schema the same as a message?
A: No, it describes the allowed message structure.
Q: What generates this project's schemas?
A: tools/gen_contracts.py.

Sources: https://json-schema.org/overview/what-is-jsonschema, https://python-jsonschema.readthedocs.io/en/stable/validate/

## JSON Lines
id: json-lines
tags: m2, protocol

What is it?
JSON Lines is a text format with one JSON value per line.

What does it do in this project?
It carries engine messages and stores recorded landmark observations.

How does it work?
Each newline ends one complete JSON value so a reader can process records separately.

Why this and not something else?
It is simple to stream and inspect without loading a whole session at once.

Where to look: engine/src/easywork/ipc/server.py

Quick check
Q: How many protocol messages go on one line?
A: One.
Q: Does a landmark recording contain camera video?
A: No, it contains observations and timestamps.

Sources: https://jsonlines.org/

## Stdin and stdout IPC
id: stdin-and-stdout-ipc
tags: m2, protocol

What is it?
Standard input and output are streams a process can use to receive and send text.

What does it do in this project?
The engine reads requests from stdin and writes responses and events to stdout.

How does it work?
The shell can connect pipes to the engine process and exchange JSON lines over them.

Why this and not something else?
It keeps the engine as a separate process without needing a network server.

Where to look: engine/src/easywork/app/__main__.py

Quick check
Q: Where does the engine read requests?
A: Standard input.
Q: What happens when stdin closes?
A: The engine stops its runtime and exits.

Sources: https://docs.python.org/3.12/library/sys.html#sys.stdin

## Record and replay
id: record-and-replay
tags: m2, testing

What is it?
Record and replay saves inputs and later feeds them back into processing.

What does it do in this project?
It stores hand landmarks and timestamps, then replays them without a camera.

How does it work?
Each observation is written as a JSON line and read in timestamp order using a fake clock.

Why this and not something else?
The same input can be reused for repeatable checks without storing camera frames.

Where to look: engine/src/easywork/replay.py

Quick check
Q: What is saved in an observation session?
A: Landmarks and their associated metadata and timestamps.
Q: Does replay need a webcam?
A: No.

Sources: https://jsonlines.org/

## Test doubles
id: test-doubles
tags: m2, testing

What is it?
A test double stands in for a real dependency during a test.

What does it do in this project?
Fake camera sources and input adapters test behavior without opening a camera or moving a cursor.

How does it work?
The fake implements the interface and records or supplies controlled values.

Why this and not something else?
Tests can check difficult cases without requiring hardware or changing the desktop.

Where to look: engine/src/easywork/platform/fake.py

Quick check
Q: Does FakeInjector move the real mouse?
A: No, it stores events in a list.
Q: Can a fake simulate an error?
A: Yes, a test can make it fail in a controlled way.

Sources: https://docs.python.org/3.12/library/unittest.mock.html

## Fake clock
id: fake-clock
tags: m2, testing

What is it?
A fake clock is a test-controlled source of time.

What does it do in this project?
It supplies timestamps while replaying observations and testing timing logic.

How does it work?
The test or replay advances its stored time instead of waiting for real time to pass.

Why this and not something else?
Tests can repeat the same timing sequence without depending on machine scheduling.

Where to look: engine/src/easywork/core/clock.py

Quick check
Q: Can this fake clock advance backward?
A: No, it rejects backward changes.
Q: Which clock does the live engine use?
A: SystemClock, which reads perf_counter_ns.

Sources: https://docs.python.org/3.12/library/time.html#time.perf_counter_ns

## Windows device listing
id: windows-device-listing
tags: m2, windows

What is it?
Windows Plug and Play tracks information about attached devices.

What does it do in this project?
The engine asks Windows for camera and image device candidates without opening a camera.

How does it work?
A fixed PowerShell query uses Get-PnpDevice and returns names and instance IDs.

Why this and not something else?
The query can list device candidates without starting video capture. It does not map them to OpenCV indices.

Where to look: engine/src/easywork/capture/devices.py

Quick check
Q: Does this device list open a camera?
A: No.
Q: Is the Windows instance ID an OpenCV camera index?
A: No, the engine does not claim that mapping.

Sources: https://learn.microsoft.com/en-us/powershell/module/pnpdevice/get-pnpdevice

## DPI awareness
id: dpi-awareness
tags: m2, windows

What is it?
DPI awareness tells Windows how a process handles displays with different scaling settings.

What does it do in this project?
The engine manifest requests per-monitor DPI awareness for the packaged Windows executable.

How does it work?
The build embeds the manifest in the executable so Windows can read the requested setting at startup.

Why this and not something else?
Cursor coordinates need a consistent interpretation when displays use different scaling. Multi-monitor behavior still needs M3 testing.

Where to look: engine/easywork.manifest

Quick check
Q: Does placing a manifest file next to source code apply it to every Python process?
A: No, the setting must be applied to the process, such as by embedding the manifest in an executable.
Q: Has multi-monitor pointing been validated in M2?
A: No, it remains part of M3.

Sources: https://learn.microsoft.com/en-us/windows/win32/hidpi/setting-the-default-dpi-awareness-for-a-process
