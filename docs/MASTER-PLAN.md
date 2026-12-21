# EASY-WORK master plan

Draft 1, written 2026-12-17. One person builds this, with an AI coding agent (Antigravity or Codex) doing a lot of the typing. Every decision below is marked proposed until the M1 spike produces real numbers. After that each one becomes accepted through a short ADR (architecture decision record) in `docs/adr/`.

## 0. Read this first

### What this file is

This is the single source of truth for the project. It holds the product thinking, the technology decision, the architecture, the contracts between modules, the roadmap, the prompts you give your coding agent at each milestone, and the learning workflow that runs beside the build.

Sections 1 to 20 answer the twenty deliverables in your brief, in the same order. Sections 21 to 25 are the working part: how to run the workflow in Antigravity or Codex, the milestone prompts, the learning log, the command reference, and the open questions.

If you only have ten minutes, read sections 0, 6, 8.2, 15 and 21.

### Two rules that override everything else

1. The air mouse is the core. Cursor movement, clicking and dragging have to be reliable before anything else gets built. Every other feature is secondary until the air mouse passes gate G1 (section 15.2). If a milestone after M3 is tempting and G1 has not passed, the answer is no.

2. EASY-WORK is an interaction layer, not a gesture mouse. Its identity is a configurable, universal layer that takes signals from several sources (gestures, voice, later other sensors), applies per-application bindings and workflows, and runs safe actions. The air mouse is the first and most demanding thing that layer does. The architecture reflects both rules: the air mouse gets a dedicated low-latency fast path, and everything else goes through one shared trigger, binding and action pipeline.

### Other ground rules

3. Local by default. Camera frames and audio never leave the machine and are never written to disk.
4. No arbitrary commands. Every action comes from a fixed, validated registry. Nothing runs a shell string.
5. Measure before optimizing. Every performance claim in this file is a target or a starting value until a benchmark in `docs/benchmarks/` says otherwise.
6. Every milestone ends with passing checks, an ADR for each real decision, and a learning log.
7. Verify before you pin. Versions, APIs and licenses named in this file were checked against sources where noted and from memory where not. The agent confirms each against official documentation before using it. Section 25 lists what I could not confirm.

## 1. Product analysis

### 1.1 What EASY-WORK is

A local-first interaction layer for Windows. It turns signals from a webcam and a microphone, and later other sensors, into actions on your computer, using bindings you can edit per application. Its first job is to be an air mouse good enough that you stop noticing it.

The vocabulary below is used everywhere in the plan, the code and the UI. Keep it consistent.

| Term | Meaning |
|---|---|
| Source | Something that produces raw readings: the webcam, the microphone, later a presence sensor or a phone camera. |
| Signal | One timestamped reading from a source, such as 21 hand landmarks or a block of audio. |
| Recognizer | Code that turns signals into triggers. |
| Trigger | A named event: `hand.gesture.open_palm`, `voice.phrase.next_slide`, `presence.arrived`. |
| Binding | A rule: when this trigger fires in this context, run this action or workflow. |
| Context | The active app, the current mode and the active profile. |
| Action | One allow-listed operation with validated parameters, such as `media.play_pause`. |
| Workflow | An ordered list of actions with simple conditions, stored as data. |
| Profile | A named set of bindings and pointer settings, usually tied to one or more apps. |
| Mode | A state such as pointer, dictation or paused that decides which triggers are live. |
| Pointer | The air mouse. It has its own fast path and does not go through bindings. |

### 1.2 Who it helps and when

- Presentations and meetings: next slide, laser-style pointing, mute, from a few steps away.
- Media from across the room: play, pause, volume, skip, with hands that are not on the keyboard.
- Accessibility: people with RSI or limited mobility who can use a hand in the air more easily than a mouse. This is the use that most needs real user testing, and EASY-WORK is not a medical device.
- Hands-busy moments: cooking with a recipe open on a laptop, workshop work, anything messy.
- Demos and teaching.

It will not replace a mouse for eight hours a day. Holding an arm in the air tires people quickly. Design for bursts, support the elbow on the desk, and say so in the product. The honest pitch is "your computer responds to you from wherever you are, in the way that suits the moment".

### 1.3 Feature value ranking

| Feature | Why it matters | Edge over alternatives | Effort | Call |
|---|---|---|---|---|
| Air mouse (move, click, drag, scroll) | Foundation; if it is flaky nobody trusts the rest | Low on its own, high if it is clearly more reliable than demos | High | Build first, gate everything on it |
| Camera off by default, visible indicator | Trust | High | Low | MVP |
| Air Mouse Lab (practice, calibration, measured accuracy) | Makes reliability measurable and teaches users | High, rare in open-source demos | Medium | MVP |
| Bindings editor (trigger to action) | This is the interaction layer showing up in the UI | High | Medium | MVP |
| Built-in system gestures | Daily value (media, volume, windows, screenshot) | Medium | Medium | MVP |
| Per-app profiles | Layer identity | High | Medium | v0.2 |
| Custom gesture builder | Layer identity | High | High | v0.3 |
| Voice commands bound through the same bindings | Layer identity | Medium | Medium | v0.4 |
| Voice dictation | Expected by users | Low: Windows already has Voice Typing and Voice Access | High | v0.4 |
| Multimodal combos (gesture plus phrase) | Layer identity | High | Medium | v0.5 |
| Floating radial menu | Convenience | Medium | Medium | v0.5 |
| Workflows (action sequences) | Layer identity | High | Medium | Basic in M6, richer later |
| Natural-language intent layer | Looks impressive | Unclear | Medium | Optional, late |
| Alternative sensors | Long-term identity | High if it works | Unknown | Research spike only |
| Brightness control | Small | Low | Low, but laptop panels only | Late |
| Android | A second product | n/a | Very high | Separate track |

### 1.4 My honest read

The identity claim is only credible once there are at least two sources (camera and microphone) and bindings that change per app. Until then this is an air mouse with a bindings editor. That is fine, and it is a good place to launch from. Do not call it a platform in public before v0.4.

The risk with the "universal layer" framing is building a framework for one user. So build the abstractions you need now (trigger, binding, action, context) and keep exactly one real source until voice lands. No plugin SDK until a second source exists and you have felt the pain of wiring it by hand.

The air mouse is the hardest part and the only part where a weekend demo and a product are far apart. A demo moves a cursor. A product does not misclick, does not drop a drag halfway, does not leave a button stuck when your hand leaves the frame, and feels the same at 9 pm under a desk lamp as at noon by a window. That gap is where most of the work goes, and section 8.2 is written around it.

Before you invest past M3, put the spike and then the M3 build in front of five people (one with RSI or similar if you can find one). Three questions: did it feel natural, where did it fail, would you use it weekly. Their answers are worth more than any section of this file.

### 1.5 Launch thinking

- Licensing: the choice is open source (MIT or Apache-2.0), open core (free air mouse and bindings, paid extras), or source-available. It changes who contributes and how you sign builds (section 17). Decide by M7, not now.
- Distribution: GitHub Releases and winget first. Microsoft Store is worth evaluating at release time because Store packages are signed by the Store. Check current eligibility and fees then.
- Name: search trademarks and domains for "EASY-WORK" before it appears in public. I could not check this.
- Accessibility angle: Google Play treats apps that serve disability needs differently on Android (section 20). The same angle may help on Windows. It also puts a duty on you to test with real users.

## 2. Existing solutions

I checked four things directly. I did not survey commercial products, so treat this as a map of the open-source and built-in neighbourhood only.

### 2.1 Ctrl-Air-Space (your reference)

From its README: a Hack the North 2020++ winner, "Current iteration is not perfect, so use at your own risk". It is an Electron and React desktop app (built on a public Electron-React boilerplate) with a Python server using mediapipe, opencv-python, scikit-learn, keyboard, pyautogui and the Azure Speech SDK. Listed actions: mouse and click, scroll, volume control, switching between windows, typing via voice input. Its own to-do list says "Improve robustness and reliability of gesture detection" and "Connect config settings from UI to Python". Voice input is optional and needs an Azure Speech key, so audio goes to a cloud service when it is used.

What it teaches: the shape (Electron or similar shell plus a Python vision process) is proven by a working project. The gaps are exactly where you want to be strong: reliability, settings that actually reach the engine, and local-only voice.

### 2.2 Project Gameface (Google)

Open source hands-free mouse driven by head movement and facial gestures through a webcam and MediaPipe face landmarks. From Google's write-up: PyAutoGUI for the mouse, PyDirectInput for keyboard, CustomTkinter for the UI, PyInstaller for packaging. It has a "gesture size" setting so each user sets how pronounced a gesture must be, separate cursor speed per direction, an adjustable smoothing control, and a live camera view so users can see what the model sees. They chose the forehead landmark over the iris because blinking made the cursor jump.

What it teaches: per-user thresholds matter more than clever models, smoothing must be adjustable, a live preview helps people self-correct, and the anchor point you track decides cursor stability. These carry straight over to hands.

### 2.3 Windows built-ins

- Voice Typing (Win+H) uses online speech recognition, so it needs a connection.
- Voice Access runs on the device after a one-time model download, controls the PC by voice, and supports a limited set of languages (English, Spanish, French and German per Microsoft's FAQ, with Japanese added in a later update).

What it teaches: voice dictation alone is not a differentiator on Windows. Voice only earns its place here as one more source feeding the same bindings as gestures.

### 2.4 Small open-source demos

Search turned up several MediaPipe gesture-mouse and volume-control projects (AirCtrl, hand_gesture_detection, a Hackster "air gesture" build). They use thumb-index distance, fixed gestures and a few hard-coded actions. This confirms that "move a cursor with your hand" is a solved demo, and the open ground is reliability, configurability and trust.

### 2.5 Where EASY-WORK stands out

| Capability | Ctrl-Air-Space | Gameface | Windows built-ins | EASY-WORK target |
|---|---|---|---|---|
| Hand-driven cursor | Listed | No (head and face) | No | Yes, core, with measured reliability |
| User-editable gesture to action mapping | Not listed | Binding of face gestures to mouse and keys | Voice commands only | Yes, per app |
| Per-app profiles | Not listed | Not listed | No | Yes |
| Custom gesture recording | Not listed | Not listed | No | Yes |
| Local-only voice | No (Azure) | n/a | Voice Access yes | Yes, as an optional source |
| Camera off until enabled, visible indicator | Not listed | Not listed | n/a | Yes, a design rule |
| Built-in practice and accuracy lab | Not listed | Not listed | No | Yes |

"Not listed" means the README or write-up I read does not mention it, not that it is proven absent.

## 3. Feasibility analysis

Classes: easy (days, well-trodden), moderate (a few weeks of tuning), difficult (open-ended tuning, real risk), experimental (unknown if it works well), platform-restricted (the OS or store limits it).

| Feature | Class | Notes |
|---|---|---|
| Webcam capture, landmarks, basic cursor movement | Easy | MediaPipe Hand Landmarker runs on CPU and is documented for Python. |
| Jitter-free, low-lag cursor | Difficult | Smoothing trades jitter for lag. Needs a speed-adaptive filter and many hours of tuning in the lab. |
| Pinch left click | Moderate | The pinch itself moves the fingertips. Needs hysteresis, a deferred press and a click lock. |
| Drag and drop, click and hold | Difficult | Any dropped frame mid-drag can drop the item. Needs grace periods and a stuck-button watchdog. |
| Double click | Moderate | Second click must land inside the OS double-click rectangle and time. |
| Right click, middle click | Moderate | Different-finger pinches. Accidental trigger risk. |
| Air scroll | Moderate | Pose-gated and velocity-based. |
| Adjustable sensitivity, active region, calibration | Moderate | Mostly UX and a good lab screen. |
| Window switching, minimize, maximize, start menu | Easy | Keyboard shortcuts through `SendInput`. Alt+Tab needs held-key handling. |
| Screenshot | Easy | Win+Shift+S or PrintScreen. |
| Lock computer | Easy | `LockWorkStation`. |
| Volume, media keys | Easy | Virtual-key codes. Absolute volume needs the Core Audio API. |
| Virtual desktops | Moderate | Win+Ctrl+Left and Right work. Creating, closing and moving windows is shakier. |
| Launch applications | Easy | Only from a registered list (section 10). |
| Brightness | Platform-restricted | Internal laptop panels via WMI. External monitors need DDC/CI and many do not respond. |
| Gestures configurable, bindings editor | Moderate | Mostly data model and UI. |
| Custom gesture builder | Difficult | Learning a reliable gesture from five samples is hard. The false-trigger test (section 8.5) is what makes it usable. |
| Temporal gestures (swipes, circles) | Difficult | Needs trajectory matching and tuning against real use. |
| Per-app profiles | Moderate | Foreground-window events are easy. UWP apps need extra resolution. |
| Elevated (admin) windows | Platform-restricted | Windows blocks injected input to higher-integrity windows unless the app is elevated or has UI access. Secure desktops cannot be controlled at all. |
| Floating radial menu | Difficult | Overlay window, no focus theft, plus gesture design so it does not fight the cursor. |
| Voice dictation | Moderate | Local models run on CPU. Latency and accuracy need tuning. |
| Voice commands separate from dictation | Moderate | A mode switch plus a small command grammar. |
| "Delete last sentence" | Moderate, limited | Works only on text EASY-WORK typed and only if the caret has not moved. |
| Multilingual voice | Difficult | Quality drops outside English for small local models. |
| Voice plus gesture combos | Experimental | Timing windows and false positives need real data. |
| Natural-language intent layer | Experimental | Mapping to the fixed registry is simple. Making it better than a plain menu is the hard part. |
| Camera-free presence sensing | Experimental | Needs hardware (for example an mmWave module) or a second device. |
| Android air mouse over other apps | Platform-restricted | Needs an Accessibility Service and passes Play policy review (section 20). |
| Linux | Platform-restricted | Wayland blocks synthetic input without portal support. |

Things that will surprise you:

- Laptop cameras often drop from 30 fps to about 15 fps in dim light because auto exposure lengthens the shutter. Your tracking rate depends on the room.
- Most of the latency you feel comes from the camera and its driver, before your code sees a frame. You can only reduce it, not remove it.
- The cursor will look steppy at 30 fps even with perfect tracking. Output interpolation (section 8.2) fixes the look.
- If the process dies while a button is down, Windows keeps the button down. The shell must release buttons when the engine exits.

## 4. Technology comparison

Each layer lists realistic options, the main pros and cons, and a verdict. "Not benchmarked" means I have not measured it and the spike may change the call.

### 4.1 Hand tracking

| Option | For | Against | Verdict |
|---|---|---|---|
| MediaPipe Hand Landmarker (Tasks API) | 21 landmarks, CPU real time, Apache-2.0, same model family on Python and Android, live-stream mode that drops frames when busy | Windows Python wheel versions have been fiddly, depth is weak, handedness has a mirroring quirk | Choose |
| Other ONNX hand models | Might be faster or more accurate | You own pre and post processing, weaker Android story | Fallback, not benchmarked |
| Depth hardware (Ultraleap, RealSense) | Precise | Needs hardware, breaks your constraint | Optional future source |
| Face or head tracking | Good accessibility modality | Not what the brief wants | Future source |

### 4.2 Engine language

| Option | For | Against | Verdict |
|---|---|---|---|
| Python 3.12 | Fastest iteration, MediaPipe is first-class, NumPy | Startup time and bundle size, pure-Python code is GIL-bound, PyInstaller binaries get antivirus attention | Choose for v0 |
| C++ with MediaPipe C++ | Best raw speed | MediaPipe Windows build issues are common in its issue tracker, slow solo iteration | No |
| Rust with ONNX Runtime | Fast, one language with the shell | You would own the whole hand pipeline | Revisit only if M1 shows Python cannot meet the latency budget |
| C# (.NET) | Excellent Win32 interop | No official MediaPipe for .NET | No |

### 4.3 Desktop shell and UI

| Option | For | Against | Verdict |
|---|---|---|---|
| Tauri 2 with React | Small installers, uses the system WebView2, built-in tray, global shortcut and sidecar support, modern UI | Some Rust to learn (kept small), depends on WebView2 | Choose |
| Electron with React | Most mature, your reference project used it | Large installer, higher idle memory | Fallback. The engine protocol keeps the UI swappable. |
| WinUI 3 or WPF | Native look | Windows-only skills, nothing shared with Android | No |
| PySide6 (Qt), one process | One language, no IPC | LGPL obligations, harder to reach a modern look, UI work can disturb the hot path | Strong second choice if Rust friction is too high |
| Flutter desktop | Shared UI with Android | Still needs an engine sidecar, smaller Windows plugin ecosystem | No |

### 4.4 Shell to engine communication

| Option | For | Against | Verdict |
|---|---|---|---|
| JSON lines over stdio (parent and child) | No listening port at all, native to Tauri sidecars | Custom protocol, preview frames travel as base64 | Choose |
| Local WebSocket or HTTP (FastAPI) | Easy to debug | A port any local process can reach, needs token and Origin checks | Dev-only flag, off in release |
| Named pipe with ACL | Strong isolation | More code on both ends | Later if needed |
| gRPC | Typed | Heavy | No |

### 4.5 Storage

SQLite through Python's standard `sqlite3` module, WAL mode. JSON files lose to it once bindings, samples and migrations exist. A plain JSON export and import covers sharing profiles.

### 4.6 Speech (v0.4, not MVP)

| Option | For | Against | Verdict |
|---|---|---|---|
| faster-whisper (CTranslate2) plus a voice activity detector | Good accuracy, runs on CPU with int8, mature | Whisper is not natively streaming, so results arrive after you pause | Start here, benchmark on your CPU |
| whisper.cpp | MIT, no Python needed | Similar latency story | Alternative |
| sherpa-onnx streaming models | True streaming partial results | More setup, model choice matters | If dictation latency is poor |
| Windows Voice Typing or Voice Access | Free, built in | Not controllable, Voice Typing is online | MVP stand-in: a binding that opens Win+H |
| Cloud APIs | Accuracy | Breaks the privacy rule | Optional and off by default |

### 4.7 Packaging and installer

| Option | For | Against | Verdict |
|---|---|---|---|
| PyInstaller `--onedir` plus Tauri bundle | Faster start than onefile, no temp extraction | Tauri's `externalBin` takes one executable, so the `_internal` folder must ship as a resource. Needs a spike. | First try |
| PyInstaller `--onefile` as sidecar | Simple, a Tauri project already does it | Unpacks to a temp folder on every start, slower, more antivirus attention | Fallback |
| Nuitka | Compiled output | More build complexity | Later |
| Relocatable Python plus wheels folder | No freezing | You maintain the layout | Fallback |
| NSIS installer via Tauri (per-user) | No admin prompt, Tauri-supported | Known same-version reinstall issue with sidecars (section 18) | Choose |
| MSI or MSIX | Enterprise and Store routes | More friction | Evaluate at release |

## 5. Final technology stack (proposed)

| Layer | Choice | Reason | Revisit if |
|---|---|---|---|
| Hand tracking | MediaPipe Hand Landmarker, Tasks API, model file bundled and hash-checked | Documented, CPU friendly, Apache-2.0, same family on Android | M1 shows it cannot hold the latency budget |
| Engine | Python 3.12 package `easywork`, threads for capture, tracking and pointer, a separate process for voice | Iteration speed and ecosystem | Latency budget missed after the optimization ladder (section 9.5) |
| Camera | OpenCV `VideoCapture`, DirectShow backend with MJPG as the first try, Media Foundation as the comparison | Both behave differently per camera, so M1 benchmarks them | Camera-specific failures |
| Math | NumPy for features, plain Python for the filters | The filters run per frame on a few numbers | Profile says otherwise |
| Input injection | Thin `ctypes` wrapper over `SendInput`, per-monitor DPI-aware manifest | Fewer dependencies, no built-in pauses, exact control | None foreseen |
| Window context | `SetWinEventHook` for foreground changes, `GetWindowThreadProcessId` plus `QueryFullProcessImageNameW` for the exe name | Events instead of polling | None |
| Volume and media | Virtual-key codes for steps, Core Audio (for example the `pycaw` library) for absolute values | Keys are simplest, Core Audio is exact | Library licensing or maintenance |
| Desktop shell | Tauri 2 (Rust), tray, global shortcut, overlay window, sidecar supervisor, updater | Small, native feel, built-in features | Rust friction too high, then Electron |
| UI | React with TypeScript (strict), Vite, Zustand for state, Tailwind with shadcn/ui components | Familiar, quick, accessible primitives | None |
| Contracts | Pydantic models in the engine generate JSON Schema, which generates TypeScript types | One source of truth | None |
| Storage | SQLite (WAL), migrations as numbered SQL files | One local file, no server, transactional | None |
| Voice (v0.4) | faster-whisper plus a VAD in a worker process | Local and good enough to start | Latency, then sherpa-onnx |
| Packaging | PyInstaller onedir, Tauri NSIS per-user installer | See 4.7 | Spike result |
| Signing | Decide at M7 (section 17) | Eligibility varies by country | n/a |
| Dev tools | `uv` (Python env), `ruff`, `pytest`, `hypothesis`, `pyright`; `pnpm`, `vitest`, `eslint`, `prettier`; `cargo`, `clippy`, `rustfmt`; `just` as the task runner; GitHub Actions on `windows-latest` | One command per job, same locally and in CI | None |

Version policy: pin exact versions in lock files at M0 after checking the latest stable releases. Do not copy version numbers from this file. For Python, 3.12 is the proposed version because what I read about MediaPipe wheels for newer Python versions was inconsistent. M0 confirms it.

License audit (verify each in M0 and record in `docs/licenses.md`):

| Component | License as far as I know | Status |
|---|---|---|
| MediaPipe | Apache-2.0 | Seen on a package index page |
| Hand landmarker model file | Check the model card | Unverified |
| OpenCV | Apache-2.0 for recent versions | Unverified |
| Tauri | MIT or Apache-2.0 | Unverified |
| React, Vite, Zustand | MIT | Unverified |
| pycaw | MIT | Unverified |
| faster-whisper, Whisper weights | MIT | Unverified |
| whisper.cpp | MIT | Seen in an article |

## 6. System architecture

### 6.1 Principles

- The pointer hot path stays inside one process and one chain of threads. No IPC, no database, no logging at info level between "frame grabbed" and "cursor moved".
- Everything that is not the pointer goes through one pipeline: recognizers produce triggers, the binding engine resolves them against the context, the executor validates and runs actions.
- The shell never touches camera frames or input injection. The engine never draws UI.
- A source is anything that emits signals. Adding a source later means adding a recognizer, not changing the binding engine.
- Every cross-process message has a schema, and the schema lives in one place (`contracts/`).

### 6.2 Process model

```mermaid
flowchart LR
  subgraph Shell["Tauri shell (Rust)"]
    Tray[Tray and global hotkey]
    Overlay[Indicator overlay window]
    Relay[Engine supervisor and relay]
  end
  subgraph UI["WebView (React)"]
    Dash[Dashboard and settings]
    Lab[Air Mouse Lab]
    Edit[Bindings and gesture builder]
  end
  subgraph Engine["Engine process (Python)"]
    Cap[Capture thread]
    Trk[Tracker thread]
    Fast[Pointer fast path]
    Rec[Recognizers]
    Bind[Binding engine]
    Exec[Action executor]
    Store[(SQLite)]
  end
  Voice["Voice worker process (v0.4)"]
  Win[Windows APIs]
  Tray --> Relay
  Dash <--> Relay
  Lab <--> Relay
  Edit <--> Relay
  Overlay --- Relay
  Relay <-->|stdio JSON lines| Engine
  Cap --> Trk
  Trk --> Fast
  Fast --> Win
  Trk --> Rec
  Rec --> Bind
  Bind --> Exec
  Exec --> Win
  Bind --- Store
  Voice -->|stdio JSON lines| Engine
```

Three processes in the full product: the shell with its WebView, the engine, and an optional voice worker. The voice worker is a separate process because model inference is CPU heavy and a crash or stall there must never delay the cursor.

### 6.3 The interaction layer

```mermaid
flowchart LR
  S1[Webcam] --> R1[Hand recognizer]
  S2[Microphone] --> R2[Voice recognizer]
  S3[Future sensors] -.-> R3[Other recognizers]
  R1 --> T((Triggers))
  R2 --> T
  R3 -.-> T
  C[Context: app, mode, profile] --> B
  T --> B[Binding engine]
  B --> A[Action or workflow]
  A --> V[Validator and risk policy]
  V --> P[Platform adapter]
  R1 ==> PTR[Pointer fast path] ==> P
```

Reading the diagram: the thick line is the air mouse. It consumes hand observations directly and drives the platform adapter without waiting for bindings. Everything else is a trigger that is matched against bindings in the current context.

Triggers are namespaced strings: `<source>.<kind>.<name>`. Examples: `hand.gesture.open_palm`, `hand.swipe.left`, `hand.pose.fist_hold`, `voice.phrase.next_slide`, `presence.arrived`. Bindings match trigger expressions (section 11.3), which can combine triggers in time.

### 6.4 Engine threads

| Thread | Job | Rule |
|---|---|---|
| Capture | Grab frames from the camera and overwrite a single-slot mailbox with the newest one | Never queue. If the tracker is busy, the old frame is dropped. |
| Tracker | Take the newest frame, run the hand model, publish a `HandObservation` | Stamps times before and after inference. |
| Pointer | Runs on the tracker thread's output: features, filters, state machine, `SendInput` | No allocation-heavy work, no logging at info, no database. |
| Output | Optional thread that interpolates cursor motion at 120 Hz or more between observations | Only added if M3 shows steppy motion. |
| Recognizers and bindings | Consume the same observations, emit triggers, resolve bindings | Work is queued so it can never block the pointer. |
| Protocol | Reads commands from stdin, writes events to stdout | Drops preview frames if the pipe is slow. |
| Context | Receives foreground window changes from the Windows event hook | Updates the context object atomically. |

MediaPipe releases the GIL during inference as far as I know. The spike confirms this by measuring pointer-path time with the tracker busy.

### 6.5 Modules

| Module | Responsibility | Depends on |
|---|---|---|
| `core` | Clock, event types, config models, metrics, errors | nothing |
| `capture` | Camera enumeration, open, latest-frame mailbox | `core` |
| `tracking` | Hand landmarker wrapper, model hash check | `core`, `capture` |
| `features` | Palm size, finger extension, pinch ratios, orientation | `core` |
| `pointer` | Mapping, filters, click state machine, scroll, clutch | `core`, `features`, `platform` |
| `recognition` | Static poses, swipes, custom gestures, trigger output | `core`, `features` |
| `bindings` | Trigger expressions, context, profiles, resolution | `core`, `storage` |
| `actions` | Registry, schemas, risk policy, executor | `core`, `platform` |
| `workflows` | Step runner over the action registry | `actions` |
| `platform` | `base` protocols, `windows` implementation, `fake` for tests | `core` |
| `storage` | SQLite access, migrations, import and export | `core` |
| `voice` | Worker process, VAD, speech model, command grammar | `core` |
| `ipc` | JSON-lines server, method handlers, event publisher | everything above |
| `app` | Wiring, lifecycle, safety watchdogs | everything above |

### 6.6 Future sensor boundary

A future source (a presence sensor, a phone camera) can be a separate process that speaks the same JSON-lines protocol and emits `signal` messages. The engine's recognizers or a small adapter turn those into triggers. This is documented but not built until a second source exists.

### 6.7 Failure handling

| Failure | Response |
|---|---|
| Camera disconnects or is taken by another app | Release buttons, stop pointer, emit `camera.state: error` with a plain message, offer retry. |
| Tracker stalls for more than 500 ms | Treat as hand lost, run the loss grace logic, restart the tracker once. |
| Engine process exits | Shell releases any held mouse buttons, hides camera indicator, offers restart. Repeated crashes stop the auto restart. |
| Session locks or the PC sleeps | Stop gesture mode, close the camera. |
| Foreground app is elevated | Show a one-time notice that input to that window is blocked. |
| SendInput returns fewer events than sent | Count it, back off, surface a warning in diagnostics. |

## 7. Data flow

### 7.1 Frame to action

1. The capture thread reads a frame and stamps `t_grab` with a monotonic clock.
2. The frame replaces whatever was in the mailbox.
3. The tracker thread takes the newest frame, converts colour order if needed, runs the hand model, and stamps `t_done`.
4. The result becomes a `HandObservation` (21 landmarks, handedness, score, both stamps).
5. The pointer path computes features, runs the engagement policy, filters the anchor, advances the click state machine, and calls the platform adapter. It stamps `t_out` after `SendInput` returns.
6. The same observation goes to the recognizers. They keep short histories and emit triggers.
7. The binding engine looks up the active profile and context, finds matching bindings, checks cooldowns and modes, and builds an `ActionRequest`.
8. The executor validates parameters against the action schema, applies the risk policy (run, ask for confirmation, or refuse), runs the handler, and logs an audit row.
9. Events (`gesture.fired`, `action.executed`, preview frames, metrics) go to the shell over stdout, rate limited.

Three stamps per frame give the numbers that matter: tracking time (`t_done - t_grab`), pointer time (`t_out - t_done`) and software latency (`t_out - t_grab`).

### 7.2 Activation

```mermaid
sequenceDiagram
  actor U as User
  participant S as Shell
  participant E as Engine
  participant C as Camera
  U->>S: Press activation hotkey
  S->>E: gesture_mode.start
  E->>C: open device, MJPG 640x480
  C-->>E: first frame
  E-->>S: event camera.state on
  S-->>U: Indicator overlay shows camera on
  E-->>S: event tracker.status hand_found
  Note over E: Pointer fast path now moves the cursor
  U->>S: Press hotkey again or inactivity timeout
  S->>E: gesture_mode.stop
  E->>C: release device
  E-->>S: event camera.state off
```

The shell turns the overlay on when it sends `start` and confirms from the engine event. If the two ever disagree, the overlay shows the more alarming state.

### 7.3 Click and drag

```mermaid
sequenceDiagram
  participant T as Tracker
  participant P as Pointer state machine
  participant W as Windows SendInput
  T->>P: observation, pinch ratio 0.45
  P->>W: move cursor to filtered anchor
  T->>P: observation, pinch ratio 0.30
  Note over P: Armed, motion damped
  T->>P: observation, pinch ratio 0.22
  Note over P: Pinch confirmed, lock point rewound 120 ms
  T->>P: anchor moves 18 px while pinched
  Note over P: Drag threshold crossed
  P->>W: button down at locked point
  P->>W: move cursor with button held
  T->>P: observation, pinch ratio 0.48
  P->>W: button up at current point
```

The values are illustrative. A pinch released before the drag threshold and the hold time sends a plain click at the locked point instead.

### 7.4 Profile switch on app change

```mermaid
sequenceDiagram
  participant OS as Windows
  participant WW as Window watcher
  participant B as Binding engine
  participant UI as UI
  OS->>WW: foreground window changed
  WW->>B: context app powerpnt.exe
  B->>B: resolve profile from app matches
  B->>UI: event profile.changed
  Note over B: Next trigger uses the new profile
```

### 7.5 Recording a custom gesture

```mermaid
sequenceDiagram
  actor U as User
  participant UI as Builder UI
  participant E as Engine
  participant D as SQLite
  U->>UI: Name gesture, choose static or dynamic
  UI->>E: record.start
  loop five or more samples
    E-->>UI: countdown event
    E-->>UI: sample captured with quality score
  end
  UI->>E: record.finish
  E->>E: compute template and threshold
  UI->>E: gesture.test
  E-->>UI: live match scores
  UI->>E: gesture.save
  E->>D: insert gesture and samples
  E-->>UI: saved with false trigger estimate
```

## 8. Gesture recognition design

### 8.1 Representation

Raw input is a `HandObservation`: 21 landmarks with normalized image coordinates (x and y from 0 to 1, z as relative depth), an optional world-coordinate set, handedness and a confidence score. Landmark indices follow MediaPipe: 0 wrist, 1 to 4 thumb, 5 to 8 index, 9 to 12 middle, 13 to 16 ring, 17 to 20 pinky, with 4, 8, 12, 16, 20 as fingertips.

Features are computed once per observation and shared by the pointer, the static recognizer and the custom matcher:

- Palm size: the mean of wrist-to-middle-knuckle (0 to 9) and index-knuckle-to-pinky-knuckle (5 to 17) distances. Every distance below is divided by it, so features do not change with how far the hand is from the camera.
- Finger extension per finger: the ratio of wrist-to-tip distance over wrist-to-middle-joint distance, with the angle at the middle joint as a second opinion. Rotation does not affect it.
- Pinch ratios: thumb tip to index, middle and ring tips, each divided by palm size.
- Palm orientation: the normal of the plane through wrist, index knuckle and pinky knuckle. Used to tell a palm facing the camera from a back of hand.
- Motion: anchor velocity from the last few observations.

Handedness caveat: MediaPipe assumes a mirrored (selfie) image when it labels hands. If you flip the frame or not, the label can come out swapped. M1 checks this with a real hand and the engine stores which convention it uses.

### 8.2 The air mouse (core spec)

This subsection is the most important in the plan. If you build it the way it reads, with the lab in section 12 to measure it, the product has a chance.

#### Anchor choice

The cursor follows a stable anchor, not the fingertip that is about to pinch. Default anchor: the midpoint of the index and middle knuckles (landmarks 5 and 9). Fingertips move when you pinch, and any anchor that moves with the pinch causes the click to land on the wrong pixel. Offer "index fingertip" as a setting for people who find it more natural, and let the lab compare the two.

#### Mapping

An active region of the camera frame maps to the screen, mirrored horizontally. Default region: roughly the central 60 percent of the width and a band of the height where a supported hand naturally sits. A four-corner calibration in the lab sets it per user and per camera position.

Two mapping modes, both built, compared in the lab, default chosen by an ADR after M3:

- Absolute: hand position inside the region maps to a screen position. Predictable, reaches the corners.
- Relative with clutch: hand motion moves the cursor, and a clutch pose (closed fist held about 200 ms) pauses tracking so you can reposition, like lifting a mouse. On resume the mapping offset is recomputed so the cursor does not jump.

Coordinates go to `SendInput` as absolute values normalized to the virtual desktop (0 to 65535), so multi-monitor setups work. The process must declare per-monitor DPI awareness in its manifest, otherwise coordinates are wrong on scaled displays.

#### Filtering

A One Euro filter (Casiez, Roussel and Vogel, CHI 2012) per axis. It smooths heavily when the hand is slow, which kills jitter at rest, and lightly when the hand is fast, which keeps lag low. Two knobs matter: `min_cutoff` (jitter at rest) and `beta` (lag at speed). Tuning order: set `beta` to 0, raise `min_cutoff` until the cursor is still enough when your hand is still, then raise `beta` until fast moves stop lagging. The lab includes a hold-still test and a fast-sweep test to do this by eye and by number.

```python
import math


class LowPass:
    def __init__(self) -> None:
        self._y: float | None = None

    def apply(self, x: float, alpha: float) -> float:
        self._y = x if self._y is None else alpha * x + (1.0 - alpha) * self._y
        return self._y

    def reset(self) -> None:
        self._y = None


def _alpha(cutoff_hz: float, dt: float) -> float:
    tau = 1.0 / (2.0 * math.pi * cutoff_hz)
    return 1.0 / (1.0 + tau / dt)


class OneEuro:
    def __init__(self, min_cutoff: float = 1.0, beta: float = 0.0, d_cutoff: float = 1.0) -> None:
        self.min_cutoff = min_cutoff
        self.beta = beta
        self.d_cutoff = d_cutoff
        self._x = LowPass()
        self._dx = LowPass()
        self._last_x: float | None = None

    def apply(self, x: float, dt: float) -> float:
        dx = 0.0 if self._last_x is None else (x - self._last_x) / dt
        self._last_x = x
        edx = self._dx.apply(dx, _alpha(self.d_cutoff, dt))
        cutoff = self.min_cutoff + self.beta * abs(edx)
        return self._x.apply(x, _alpha(cutoff, dt))
```

Use the real inter-frame `dt` from the stamps, not a constant, because camera frame rate varies with light.

Output interpolation: at 30 fps the cursor moves in 33 ms steps even when tracking is perfect. If M3 shows this looks steppy, add an output thread that moves the cursor toward the latest filtered target at 120 Hz or more with a critically damped step. It adds a little delay, so compare it in the lab, and consider short linear prediction as an experiment.

#### Engagement

Default: the pointer is engaged while a hand is visible inside the active region and the clutch pose is not held. Leaving the region or losing the hand disengages it. A setting adds "pointer pose required" (index extended) for people who gesture a lot while talking.

#### Click, drag and the state machine

```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> Tracking: hand present and engaged
  Tracking --> Idle: hand lost or disengaged
  Tracking --> Armed: pinch ratio below arm threshold
  Armed --> Tracking: ratio rises above arm threshold
  Armed --> Pressed: pinch confirmed
  Pressed --> Dragging: moved past drag threshold or held long enough
  Pressed --> Tracking: released, click sent
  Dragging --> Tracking: released, drop
  Pressed --> Lost: hand lost
  Dragging --> Lost: hand lost
  Lost --> Tracking: hand back within grace time
  Lost --> Idle: grace expired, button released
```

Rules that make it reliable:

1. Hysteresis. Enter the pinch below one threshold and leave it above a higher one, and require a couple of consecutive frames to confirm. Without it, a pinch ratio that hovers near the threshold fires repeated clicks.

```python
from dataclasses import dataclass


@dataclass
class PinchDetector:
    enter: float = 0.28  # starting values, tuned in the lab
    exit: float = 0.42
    confirm_frames: int = 2
    pinched: bool = False
    _count: int = 0

    def update(self, ratio: float) -> bool:
        if self.pinched:
            if ratio > self.exit:
                self.pinched = False
                self._count = 0
        else:
            self._count = self._count + 1 if ratio < self.enter else 0
            if self._count >= self.confirm_frames:
                self.pinched = True
        return self.pinched
```

2. Arming. A looser threshold (for example 0.45) puts the pointer in `Armed`, where cursor gain drops sharply. This removes most of the drift that happens while the fingers close.
3. Click lock with rewind. The pointer keeps the last 250 ms of anchor positions. When a pinch is confirmed, the click point is the position from about 120 ms earlier, before the fingers started moving. This is a design hypothesis to test in M3, not a known-good number.
4. Deferred press. Confirming a pinch does not press the button. If the pinch is released before the drag threshold and the hold time (starting values: 12 px and 300 ms), the engine sends a click (down and up) at the locked point. If the anchor moves past the threshold or the pinch is held, the engine sends button down at the locked point and then follows the hand. This avoids half-pressed clicks and long-press behaviour in apps. An immediate-press variant is built behind a setting so the lab can compare.
5. Double click. A second pinch inside the OS double-click time (`GetDoubleClickTime`) and double-click rectangle reuses the first click's locked point, so the OS recognizes the pair.
6. Right and middle click. Thumb to middle fingertip is right click, thumb to ring fingertip is middle click. Both are clicks only, no drag.
7. Loss grace. If the hand disappears while a button is down, hold the state for a grace period (starting value 250 ms). If the hand returns, continue. If not, release the button. Never leave it down.
8. Stuck-button watchdog. The engine tracks which buttons it believes are down and releases them on exit, on stop, on error, and when gesture mode ends. The shell also sends a release for both buttons when the engine process exits.
9. Panic. A global hotkey (configurable) stops gesture mode instantly and releases all buttons.

#### Scrolling

A two-finger pose (index and middle extended, ring and pinky curled) held for about 150 ms enters scroll mode. Vertical offset of the anchor from where scrolling started becomes scroll speed through a dead zone and a gentle curve. Wheel events use multiples of 120 units (`WHEEL_DELTA`). Leaving the pose exits scroll mode. Horizontal scroll uses the horizontal offset behind a setting.

#### Starting parameters

All of these are placeholders until the lab and M1 data replace them. The tuning procedure matters more than the numbers.

| Parameter | Starting value | Range to explore |
|---|---|---|
| Capture | 640x480, 30 fps, MJPG | 1280x720, 60 fps if the camera really delivers it |
| Active region | central 60 percent width | per user calibration |
| One Euro `min_cutoff` | 1.0 Hz | 0.3 to 3 |
| One Euro `beta` | tune from 0 upward | n/a |
| Pinch enter, exit | 0.28, 0.42 of palm size | 0.2 to 0.5 |
| Pinch confirm frames | 2 | 1 to 4 |
| Arm threshold | 0.45 | 0.35 to 0.6 |
| Armed gain | 0.2 | 0 to 0.5 |
| Rewind | 120 ms | 0 to 250 |
| Drag threshold | 12 px | 6 to 30 |
| Hold to drag | 300 ms | 150 to 500 |
| Loss grace | 250 ms | 100 to 500 |
| Clutch pose hold | 200 ms | 100 to 400 |
| Scroll entry hold | 150 ms | 100 to 300 |

### 8.3 Static poses

A small rule-based classifier over the features: open palm, fist, point, pinch (the three kinds), peace or two-finger, three fingers, thumbs up, plus a few others. Each rule is a set of per-finger extended or curled conditions with margins, and each pose needs to be held for a minimum number of frames to fire `hand.pose.<name>`. Rules first, because they are explainable and need no data. A learned classifier can replace weak rules later, trained from recorded sessions.

### 8.4 Dynamic gestures

Swipes (left, right, up, down) and later circles are recognized from a sliding window of palm-center positions: displacement over a time window, direction, peak speed, and a straightness check. Release into a cooldown (starting value 700 ms) so one swipe fires once and the return motion is ignored. The return-stroke rule matters most: a fast swipe left is followed by a hand coming back right, and without a refractory rule that fires the opposite gesture.

### 8.5 Custom gestures

Static custom gestures. The user records at least five samples. Each sample is a feature vector (normalized landmark positions relative to the wrist and scaled by palm size, plus finger extension values). The template is the set of samples. Matching uses distance to the nearest samples. The threshold is set from the samples themselves (mean plus a few standard deviations of the within-gesture distances) and then tightened by a false-trigger test.

Dynamic custom gestures. Record at least five trajectories, resample each to a fixed number of points, normalize position and scale, and match with a simple template matcher (the $1 recognizer family) or dynamic time warping. Reject gestures that are too short, too slow or too similar to built-in swipes.

False-trigger test. After recording, the builder runs the new gesture against a stored idle session (landmarks only, a few minutes of ordinary hand movement, recorded once during onboarding with consent). It reports how many times the gesture would have fired. A gesture that fires during idle use is refused or must be made stricter. This test is what separates a usable builder from a frustrating one.

Rejection. Every recognizer has a "none of the above" outcome and a confidence floor. A pose that sits between two gestures should fire neither.

### 8.6 Calibration

- Camera and region: four-corner reach test in the lab, plus a distance and posture hint ("sit about arm's length from the camera, elbow supported").
- Pointer feel: the lab runs hold-still and fast-sweep tests and suggests `min_cutoff` and `beta` values. The user can accept or tune by hand.
- Per-user pinch thresholds: the user pinches and releases a few times, and the thresholds are set from the measured open and closed ratios.
- Stored per camera, because a different camera or position changes everything.

### 8.7 Debounce summary

| Mechanism | Used for |
|---|---|
| Hysteresis | Pinch, pose entry and exit |
| Minimum hold frames | Poses, clutch, scroll entry |
| Refractory period | Swipes |
| Binding cooldown | Every discrete action (default 800 ms) |
| Rate limit | At most three discrete actions per second overall |
| Mode gating | Triggers only match when their mode is active |

## 9. Latency and performance plan

### 9.1 What is measured

| Metric | How | Starting target (replace with M1 data) |
|---|---|---|
| Tracking time | `t_done - t_grab` per frame | p95 under 25 ms |
| Pointer time | `t_out - t_done` | p95 under 2 ms |
| Software latency | `t_out - t_grab` | p95 under 40 ms |
| Motion to cursor | Phone slow-motion video of hand and screen, count frames between hand motion and cursor motion (at 240 fps one frame is about 4 ms) | median under 100 ms, p95 under 150 ms |
| Effective frame rate | Frames processed per second, logged each second | at least 25 fps in normal light |
| CPU, gesture mode on | Sampled once per second (`psutil`), per process | under 15 percent of total on a mid-range 4-core laptop |
| CPU, idle | Same | under 1 percent |
| Memory | Resident set size | idle under 150 MB total, active under 400 MB |
| Rest jitter | Hand held still 10 s, peak-to-peak cursor movement | under 4 px at 1080p |

These numbers are my starting guesses. M1 replaces them with measured ones for your machine, and the ADR from M1 records the budget.

### 9.2 Instruments

- A `metrics` module in the engine collects the three stamps per frame into a ring buffer and writes percentiles each second. Overhead must be small enough to leave on.
- `tools/bench` has repeatable scripts: capture-only, tracker-only on a recorded video, full pipeline with a fake injector, and a pointer replay from a recorded landmark file.
- `py-spy` and `cProfile` for hotspots.
- The phone slow-motion method for true end-to-end latency, repeated after any change to capture or filtering.
- Test on battery and on the "best performance" power plan. Battery saver can change results a lot.

### 9.3 Record and replay

The engine can record landmark sessions (landmarks and timestamps, no video) to JSON lines and replay them through the pointer and recognizers with a fake clock. This gives deterministic regression tests for filters, the click state machine and gesture recognition, tuning without a camera, and shared fixtures for a later Android port. It is built in M2 because everything after it depends on it.

### 9.4 Benchmark protocol

Each benchmark run writes a file to `docs/benchmarks/` with: date, machine (CPU, RAM, Windows build, camera model), power plan, scenario, commit hash, and the metrics above. Compare against the previous run for the same scenario. A change that makes a p95 metric more than 10 percent worse needs an explanation in the ADR or pull request.

### 9.5 Optimization ladder

Climb in order and stop when the budget is met.

1. Measure and find where the time goes.
2. Camera settings: MJPG, resolution, requested fps, backend (DirectShow or Media Foundation), exposure behaviour in dim light.
3. Latest-frame-only mailbox (already the design).
4. Smaller model input or lower processing resolution.
5. Avoid copies and colour conversions.
6. Move per-frame Python math to NumPy only where the profiler says so.
7. Hardware acceleration if the Python package supports it on Windows (unverified).
8. Output interpolation for smoothness, optional prediction.
9. A different hand model, or a native tracker (last resort).

## 10. Privacy and security

### 10.1 Rules

- Process everything locally. No frame, audio clip, transcript or landmark leaves the machine.
- Do not write raw frames or audio to disk. The only frame stored is the newest one in memory.
- The camera opens only after an explicit user command and closes on stop, timeout, exit, session lock and sleep.
- Whenever the camera or microphone is active, a visible always-on-top indicator shows it, driven by the shell and cross-checked with the engine.
- Camera and microphone have separate toggles.
- No arbitrary command execution. Actions come from the registry, parameters are validated, risky actions need confirmation.
- No network calls in the engine. If an update check or crash report is added later, it lives in the shell, is off or opt-in, and never sends camera or audio data.

### 10.2 Data inventory

| Item | Where it lives | Retention | Leaves the device |
|---|---|---|---|
| Camera frames | RAM, newest only | Overwritten each frame | Never |
| Preview frames | RAM, downscaled, sent to the UI only while a preview is visible | Dropped | Never |
| Live landmarks | RAM ring buffer, a few seconds | Rolling | Never |
| Recorded landmark sessions | Files in the app data folder, only when you start a recording | Until you delete them | Only if you attach one to a bug report |
| Gesture samples | SQLite, landmarks only | Until you delete the gesture | Never |
| Settings, profiles, bindings | SQLite | Until changed | Only through a manual export |
| Audio | RAM chunks, no recordings | Seconds | Never |
| Transcripts | RAM, not stored by default | Seconds | Never |
| Logs | Rotating file, no frames or transcripts, action ids only | 7 days | Never, you can export one |
| Action audit log | SQLite, capped at 1000 rows | Rolling | Never |

### 10.3 Threats

| Threat | Mitigation |
|---|---|
| Camera or mic on without the user knowing | Engine opens devices only on a shell command. Overlay comes from the shell. Auto-off on timeout, lock, sleep and exit. |
| Another local process drives the engine | No listening socket in release builds. The only channel is the parent-child pipe. The dev WebSocket exists only behind a flag that release builds do not include. |
| A shared profile runs something harmful | Profiles are data. Actions come from the allow-list. `app.launch` only runs apps registered by the user with fixed arguments. Importing a profile shows a diff and needs approval. |
| Accidental destructive action | Risk levels, confirmation for risky actions, cooldowns, rate limit, panic hotkey. |
| Stuck mouse button | Watchdogs in engine and shell (section 8.2). |
| Prompt injection into a future intent layer | The model only outputs registry ids and parameters, validated by schema. Window titles, clipboard text and transcripts are never inserted into prompts as instructions. |
| Supply chain | Lock files with hashes, pinned and hash-checked model file, license audit, few dependencies, signed releases, signed update manifests. |
| Hijacked update channel | Tauri updater verifies signatures with a key you keep offline. |
| Antivirus false positives | Code signing, no global keyboard hooks (use `RegisterHotKey`), no code injection, submit builds to vendors when flagged, publish hashes. |
| Hand geometry as personal data | Keep it local, say so in the privacy policy, and do not collect it. |

### 10.4 Action registry and risk policy

Every action is registered in code with an id, a parameter schema, a risk level, and a handler per platform.

| Risk | Examples | Policy |
|---|---|---|
| safe | `media.play_pause`, `media.volume_step`, `window.switch`, `screenshot.region`, `system.lock` | Runs immediately |
| caution | `app.launch` (registered apps), `keys.combo` from a user-defined list | Confirmed once when the binding is created, with a plain-language description |
| confirm | Combos containing Alt+F4 or Delete, sleep, restart, shutdown | A visible prompt each time with a countdown. Accept by air-mouse click, a voice "confirm" or Enter. Timeout cancels. |
| blocked | Raw shell commands, registry edits, file deletion, downloads | Not implemented |

Elevated windows and secure desktops cannot receive injected input. The UI tells the user instead of failing silently.

### 10.5 Windows privacy settings

On first run, check that desktop apps are allowed to use the camera in Windows privacy settings and show instructions when they are not. The same applies to the microphone.

## 11. Database design

SQLite file at `%APPDATA%\EasyWork\easywork.db`, opened in WAL mode with foreign keys on. The engine is the only writer. The UI reads and writes through protocol methods. Schema changes are numbered SQL files in `engine/src/easywork/storage/migrations/` applied in order and recorded in `schema_migrations`.

### 11.1 Schema

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE schema_migrations (
  version    INTEGER PRIMARY KEY,
  applied_at TEXT NOT NULL
);

CREATE TABLE settings (
  key        TEXT PRIMARY KEY,
  value      TEXT NOT NULL CHECK (json_valid(value)),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);

CREATE TABLE profiles (
  id                INTEGER PRIMARY KEY,
  name              TEXT NOT NULL UNIQUE,
  is_default        INTEGER NOT NULL DEFAULT 0 CHECK (is_default IN (0, 1)),
  pointer_overrides TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(pointer_overrides)),
  created_at        TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  updated_at        TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);
CREATE UNIQUE INDEX one_default_profile ON profiles (is_default) WHERE is_default = 1;

CREATE TABLE app_matches (
  id            INTEGER PRIMARY KEY,
  profile_id    INTEGER NOT NULL REFERENCES profiles (id) ON DELETE CASCADE,
  exe_name      TEXT NOT NULL COLLATE NOCASE,
  title_pattern TEXT,
  priority      INTEGER NOT NULL DEFAULT 0
);
CREATE INDEX idx_app_matches_exe ON app_matches (exe_name);

CREATE TABLE gestures (
  id         INTEGER PRIMARY KEY,
  slug       TEXT NOT NULL UNIQUE,
  name       TEXT NOT NULL,
  kind       TEXT NOT NULL CHECK (kind IN ('builtin_static', 'builtin_dynamic', 'custom_static', 'custom_dynamic')),
  definition TEXT NOT NULL CHECK (json_valid(definition)),
  threshold  REAL,
  enabled    INTEGER NOT NULL DEFAULT 1 CHECK (enabled IN (0, 1)),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);

CREATE TABLE gesture_samples (
  id         INTEGER PRIMARY KEY,
  gesture_id INTEGER NOT NULL REFERENCES gestures (id) ON DELETE CASCADE,
  features   TEXT NOT NULL CHECK (json_valid(features)),
  quality    REAL,
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);

CREATE TABLE registered_apps (
  id         INTEGER PRIMARY KEY,
  slug       TEXT NOT NULL UNIQUE,
  name       TEXT NOT NULL,
  exe_path   TEXT NOT NULL,
  fixed_args TEXT NOT NULL DEFAULT '[]' CHECK (json_valid(fixed_args))
);

CREATE TABLE workflows (
  id         INTEGER PRIMARY KEY,
  slug       TEXT NOT NULL UNIQUE,
  name       TEXT NOT NULL,
  steps      TEXT NOT NULL CHECK (json_valid(steps)),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  updated_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);

CREATE TABLE bindings (
  id              INTEGER PRIMARY KEY,
  profile_id      INTEGER NOT NULL REFERENCES profiles (id) ON DELETE CASCADE,
  trigger_expr    TEXT NOT NULL CHECK (json_valid(trigger_expr)),
  target_kind     TEXT NOT NULL CHECK (target_kind IN ('action', 'workflow')),
  action_id       TEXT,
  workflow_id     INTEGER REFERENCES workflows (id) ON DELETE RESTRICT,
  params          TEXT NOT NULL DEFAULT '{}' CHECK (json_valid(params)),
  mode            TEXT NOT NULL DEFAULT 'pointer',
  cooldown_ms     INTEGER NOT NULL DEFAULT 800,
  require_confirm INTEGER NOT NULL DEFAULT 0 CHECK (require_confirm IN (0, 1)),
  enabled         INTEGER NOT NULL DEFAULT 1 CHECK (enabled IN (0, 1)),
  CHECK (
    (target_kind = 'action'   AND action_id IS NOT NULL AND workflow_id IS NULL) OR
    (target_kind = 'workflow' AND workflow_id IS NOT NULL AND action_id IS NULL)
  )
);
CREATE INDEX idx_bindings_profile ON bindings (profile_id, enabled);

CREATE TABLE voice_phrases (
  id           INTEGER PRIMARY KEY,
  profile_id   INTEGER REFERENCES profiles (id) ON DELETE CASCADE,
  phrase       TEXT NOT NULL,
  trigger_slug TEXT NOT NULL,
  language     TEXT NOT NULL DEFAULT 'en'
);

CREATE TABLE calibrations (
  id         INTEGER PRIMARY KEY,
  camera_id  TEXT NOT NULL,
  data       TEXT NOT NULL CHECK (json_valid(data)),
  created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now'))
);

CREATE TABLE action_log (
  id        INTEGER PRIMARY KEY,
  at        TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
  action_id TEXT NOT NULL,
  source    TEXT NOT NULL,
  outcome   TEXT NOT NULL,
  app       TEXT
);
```

A profile with `is_default = 1` always exists and acts as the fallback. The audit log is trimmed to the newest 1000 rows after each insert batch.

### 11.2 Settings keys

Settings are small JSON values under dotted keys.

```json
{
  "general.start_with_windows": false,
  "general.activation_hotkey": "Ctrl+Alt+G",
  "general.panic_hotkey": "Ctrl+Alt+Esc",
  "general.inactivity_timeout_s": 60,
  "camera.device_id": null,
  "camera.width": 640,
  "camera.height": 480,
  "camera.fps": 30,
  "pointer.mapping_mode": "absolute",
  "pointer.anchor": "knuckles",
  "pointer.one_euro": { "min_cutoff": 1.0, "beta": 0.0 },
  "pointer.pinch": { "enter": 0.28, "exit": 0.42, "confirm_frames": 2 },
  "pointer.press_mode": "deferred",
  "privacy.preview_enabled": true,
  "voice.enabled": false
}
```

### 11.3 Trigger expressions and workflows

Trigger expressions are small JSON trees. Three forms exist.

```json
{ "trigger": "hand.pose.open_palm" }
```

```json
{
  "all_within_ms": 1500,
  "of": [
    { "trigger": "hand.pose.fist_hold" },
    { "trigger": "voice.phrase.next_slide" }
  ]
}
```

```json
{
  "seq": [
    { "trigger": "hand.swipe.left" },
    { "trigger": "hand.swipe.left" }
  ],
  "within_ms": 1200
}
```

Workflow steps are a list. Each step names a registry action and its parameters. There are no loops, no variables and no scripting.

```json
[
  { "action": "app.launch", "params": { "app": "vscode" } },
  { "action": "profile.activate", "params": { "profile": "Dev" }, "wait_ms": 300 },
  { "action": "media.volume_set", "params": { "percent": 30 }, "on_error": "continue" }
]
```

Gesture `definition` for a custom static gesture stores the normalization version and the template settings. Samples live in `gesture_samples`. Keep the format versioned so old gestures can be migrated.

## 12. UI and UX design

### 12.1 Principles

- Usable by the thing it controls. Every control must be reachable with the air mouse: targets at least 44 px, generous spacing, no hover-only actions, no tiny sliders without a numeric alternative. If the dashboard is painful to use with the air mouse, the air mouse is not good enough yet.
- Honest state. The user can always see whether the camera and microphone are on, whether a hand is found, and what the engine thinks it saw.
- Settings explain themselves. Each pointer setting shows its effect live in the preview or the lab.
- Dark and light themes from design tokens. Keyboard accessible, screen-reader labels, respects reduced motion.

### 12.2 Screens

| Screen | Contents |
|---|---|
| First run | Camera permission check, camera choice, posture and distance guide, four-corner calibration, a short guided practice in the lab, privacy summary in plain words |
| Dashboard | Large gesture mode switch, camera and mic state, live preview with landmark overlay and the current pose, active profile, last few actions, frame rate and latency readout |
| Air Mouse Lab | Practice tasks (see 12.4), accuracy scores per run, tuning sliders with immediate effect, calibration, preset feels (precise, balanced, fast) |
| Bindings | Table of triggers to actions for the active profile, add and edit dialog, test button, conflict warnings, risk badges |
| Profiles | List, app matches (pick a running app or an exe), per-profile pointer overrides, import and export |
| Gesture builder | Wizard: name, static or dynamic, record samples with countdown and quality, test live, false-trigger check, assign action |
| Voice (v0.4) | Dictation and command mode, language, model choice, phrase list, microphone test |
| Workflows | Step list editor over the allowed actions, run button, dry run |
| Settings | General, Camera, Pointer, Privacy (what is stored, clear data buttons), Performance, Advanced (diagnostics export, logs, recording sessions) |
| Diagnostics | Live metrics, camera info, last errors, copy report |

### 12.3 Tray, overlays and shortcuts

Tray menu: gesture mode on or off, camera on or off, pause for 15 minutes, open dashboard, panic stop, quit. Overlays are separate small always-on-top windows that ignore mouse input and do not take focus: the camera and microphone indicator (always visible while active), the confirmation prompt for risky actions, a toast for action feedback, and in v0.5 the radial menu. Global shortcuts: activation toggle and panic stop, both configurable.

### 12.4 The Air Mouse Lab

This screen is both the tuning tool and the acceptance test for gate G1. Tasks:

1. Targets: 20 randomly placed 48 px targets, click each. Reports hit rate, misses, time per target.
2. Hover without clicking: move the pointer over a grid of buttons for two minutes without clicking. Reports unintended clicks.
3. Drag and drop: move tiles into slots, then drag a window-title-style bar, then select text. Reports completed drags and drops that dropped early.
4. Hold still: ten seconds, reports peak-to-peak cursor movement.
5. Fast sweep: left-right sweeps, reports lag by comparing hand position to cursor position.
6. Tracking loss: leave and re-enter the frame on prompt, reports stuck buttons and re-entry jumps.

Each run saves its numbers (not video) so you can see progress and compare settings.

### 12.5 Key flows

First run: open app, camera check, pick camera, calibrate region, three-minute guided lab run, enable gesture mode, optional "start with Windows".

Daily use: press the hotkey, indicator turns on, use your hand, press the hotkey or let the timeout end it.

Create a binding: Bindings screen, add, pick trigger (list or "listen" and perform it), pick action, test, save.

Record a gesture: Gesture builder wizard (section 7.5).

### 12.6 Error and empty states to design up front

No camera found, camera busy in another app, camera permission blocked by Windows, hand not found for 10 seconds, low light warning, elevated window in front, engine crashed and restarted, model file missing or hash mismatch, no bindings yet.

## 13. Project folder structure

```text
easy-work/
  AGENTS.md                     always-on rules for the coding agent
  README.md
  justfile                      task runner recipes
  .agents/skills/               workflow skills (ew-*)
  docs/
    MASTER-PLAN.md
    PROGRESS.md
    STYLE.md
    licenses.md
    adr/                        decision records
    benchmarks/                 dated benchmark results
    learning/                   per-milestone learning logs, glossary
  contracts/
    schema/                     generated JSON Schema from the engine
    ts/                         generated TypeScript types
  engine/
    pyproject.toml
    src/easywork/
      core/  capture/  tracking/  features/  pointer/
      recognition/  bindings/  actions/  workflows/
      platform/  base/  windows/  fake/
      storage/  migrations/
      voice/  ipc/  app/
    tests/
      unit/  integration/  fixtures/sessions/
  apps/desktop/
    package.json
    src/                        React UI
      screens/  components/  store/  lib/protocol/
    src-tauri/
      tauri.conf.json  capabilities/  src/
      binaries/                 built engine goes here
  models/
    models.lock.json            URL and sha256 per model file
  tools/
    doctor.py  fetch_models.py  learn.py  bench/  replay/  gen_contracts.py
  .github/workflows/            CI and release
```

Models are not committed. `tools/fetch_models.py` downloads them and checks the hash in `models/models.lock.json`.

## 14. API and module contracts

### 14.1 Core types (engine)

```python
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal, Protocol, Sequence

import numpy as np


@dataclass(frozen=True, slots=True)
class Frame:
    seq: int
    t_grab_ns: int
    image: np.ndarray  # height x width x 3, colour order documented in the ADR


@dataclass(frozen=True, slots=True)
class Landmark:
    x: float
    y: float
    z: float


@dataclass(frozen=True, slots=True)
class HandObservation:
    seq: int
    t_grab_ns: int
    t_done_ns: int
    handedness: Literal["left", "right"]
    score: float
    landmarks: tuple[Landmark, ...]  # exactly 21
    world: tuple[Landmark, ...] | None = None


@dataclass(frozen=True, slots=True)
class Trigger:
    id: str  # for example "hand.pose.open_palm"
    source: str  # "hand", "voice", "presence"
    t_ns: int
    confidence: float = 1.0
    payload: dict = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class Context:
    app_exe: str | None
    window_title: str | None
    mode: str
    profile_id: int


@dataclass(frozen=True, slots=True)
class ActionRequest:
    request_id: str
    action_id: str
    params: dict
    origin: Trigger | None = None


@dataclass(frozen=True, slots=True)
class ActionResult:
    ok: bool
    error_code: str | None = None
    detail: str | None = None
```

### 14.2 Module protocols

```python
class FrameSource(Protocol):
    def open(self, device_id: str | None, width: int, height: int, fps: int) -> None: ...
    def read_latest(self, timeout_s: float) -> Frame | None: ...
    def close(self) -> None: ...


class HandTracker(Protocol):
    def process(self, frame: Frame) -> HandObservation | None: ...
    def close(self) -> None: ...


class Recognizer(Protocol):
    def update(self, obs: HandObservation | None, now_ns: int) -> Sequence[Trigger]: ...
    def reset(self) -> None: ...


class PointerController(Protocol):
    def update(self, obs: HandObservation | None, now_ns: int) -> None: ...
    def release_all(self) -> None: ...


class InputInjector(Protocol):
    def move_abs(self, x_norm: int, y_norm: int) -> None: ...
    def button(self, which: Literal["left", "right", "middle"], down: bool) -> None: ...
    def wheel(self, dy: int, dx: int = 0) -> None: ...
    def key_combo(self, keys: Sequence[str]) -> None: ...
    def type_text(self, text: str) -> None: ...


class WindowWatcher(Protocol):
    def current(self) -> Context: ...
    def subscribe(self, callback) -> None: ...
    def close(self) -> None: ...


class ActionHandler(Protocol):
    action_id: str
    risk: Literal["safe", "caution", "confirm"]

    def validate(self, params: dict) -> dict: ...
    def run(self, params: dict) -> ActionResult: ...


class BindingEngine(Protocol):
    def on_trigger(self, trigger: Trigger, ctx: Context) -> Sequence[ActionRequest]: ...
    def reload(self) -> None: ...
```

Every protocol has a fake implementation in `platform/fake` or the module's test helpers, so the pointer, recognizers and bindings can be tested without a camera, a display or Windows.

### 14.3 Shell to engine protocol

Transport: UTF-8 JSON lines over the engine's stdin and stdout. One message per line, no embedded newlines. Logs go to stderr and never to stdout. Messages carry a protocol version.

Envelope:

```json
{ "v": 1, "type": "req", "id": "c41", "method": "gesture_mode.start", "params": {} }
```

```json
{ "v": 1, "type": "res", "id": "c41", "ok": true, "result": { "camera": "Integrated Camera" } }
```

```json
{ "v": 1, "type": "res", "id": "c42", "ok": false, "error": { "code": "camera_busy", "message": "Another app is using the camera." } }
```

```json
{ "v": 1, "type": "evt", "event": "camera.state", "data": { "state": "on" } }
```

Methods:

| Method | Purpose |
|---|---|
| `engine.hello` | Version handshake, capabilities, protocol version |
| `gesture_mode.start`, `gesture_mode.stop` | Open and close the camera and run the pointer |
| `camera.list`, `camera.select` | Enumerate and choose a camera |
| `preview.subscribe`, `preview.unsubscribe` | Start and stop preview events |
| `settings.get`, `settings.set` | Read and write settings |
| `calibration.start`, `calibration.finish` | Region and pinch calibration |
| `lab.start`, `lab.stop` | Air Mouse Lab sessions and results |
| `gestures.list`, `gestures.save`, `gestures.delete` | Gesture CRUD |
| `record.start`, `record.finish`, `gesture.test` | Gesture builder |
| `bindings.list`, `bindings.save`, `bindings.delete` | Bindings CRUD |
| `profiles.list`, `profiles.save`, `profiles.delete`, `profiles.export`, `profiles.import` | Profiles |
| `actions.list`, `actions.test` | Registry listing and dry run |
| `workflows.list`, `workflows.save`, `workflows.run` | Workflows |
| `voice.start`, `voice.stop`, `voice.set_mode` | Voice (v0.4) |
| `panic.stop` | Stop everything, release buttons |
| `diagnostics.get` | Metrics and environment report |

Events:

| Event | Data |
|---|---|
| `camera.state` | `on`, `off`, `error` with a message |
| `mic.state` | same |
| `tracker.status` | `hand_found`, `hand_lost`, fps |
| `preview.frame` | Small JPEG as base64, landmarks, current pose |
| `gesture.fired` | Trigger id and confidence |
| `action.executed` | Action id, outcome |
| `confirm.request` | Prompt text and timeout for risky actions |
| `profile.changed` | New profile and app |
| `metrics.tick` | Latency percentiles, fps, CPU |
| `error` | Code and message for anything the user should see |

Error codes are lowercase snake case from a closed list in `contracts/`. Unknown methods return `unknown_method`. Unknown protocol versions fail the handshake.

Rules: the engine never blocks writing events (a bounded queue drops preview frames first). The shell relays messages without interpreting most of them, so adding a method needs no Rust change.

### 14.4 Contract workflow

Pydantic models in `engine/src/easywork/ipc/models.py` define every params, result and event. `tools/gen_contracts.py` writes JSON Schema to `contracts/schema/` and TypeScript types to `contracts/ts/`. CI fails if the generated files are out of date. Contract tests start the engine with a fake camera and fake injector, send each method, and validate every response and event against the schema.

### 14.5 Shell responsibilities (Rust)

Spawn the engine sidecar and restart it with backoff, relay messages between the WebView and the engine, register the global hotkeys, own the tray, show and hide the overlay windows, enforce single instance, run the updater, release both mouse buttons if the engine exits, stop gesture mode on session lock and sleep, and expose a small set of Tauri commands to the UI. Keep it under a few hundred lines. Anything that can live in the engine or the UI does.

### 14.6 UI protocol client

```ts
// apps/desktop/src/lib/protocol/client.ts (shape only)
export interface EngineClient {
  call<M extends keyof Methods>(method: M, params: Methods[M]["params"]): Promise<Methods[M]["result"]>;
  on<E extends keyof Events>(event: E, handler: (data: Events[E]) => void): () => void;
}
```

`Methods` and `Events` come from the generated types, so a rename in the engine is a compile error in the UI.

## 15. Implementation roadmap

### 15.1 Milestones

There are no dates because you have no deadline. Effort uses relative sizes: S (days), M (one to two weeks), L (several weeks), XL (more than a month, expect surprises). The order differs from your brief on purpose: the air mouse gets three gated steps, voice moves after the first public release, and the shell arrives before profiles so the lab can exist.

| Id | Name | Effort | Depends on | Exit |
|---|---|---|---|---|
| M0 | Bootstrap | S | none | Repo, tools, CI and skills work. `just doctor` and `just check` pass on an empty skeleton. |
| M1 | Technical spike (throwaway) | M | M0 | Numbers for capture, tracking, latency and CPU. Gate G0. |
| M2 | Engine core | M | G0 | Pipeline, mailbox, metrics, record and replay, protocol skeleton, trigger and binding skeleton. |
| M3 | Air mouse | XL | M2 | Move, click, drag, scroll, calibration. Gate G1. |
| M4 | Gesture engine and actions | L | G1 | Static poses, swipes, action registry, system actions. |
| M5 | Desktop shell | L | G1 | Tauri and React app: tray, hotkeys, overlay, dashboard, preview, Air Mouse Lab. |
| M6 | Persistence and bindings | M | M4, M5 | SQLite, bindings editor, basic workflows, settings. |
| M7 | Packaging and public beta | L | M6 | Installer, signing decision, docs, privacy page. Gate G2 and release v0.1.0. |
| M8 | App profiles | M | M7 | Active-window context and per-app profiles. v0.2. |
| M9 | Custom gesture builder | L | M8 | Recording, matching, false-trigger test. v0.3. |
| M10 | Voice | L | M8 | Dictation, commands, voice triggers into bindings. v0.4. |
| M11 | Combos and radial menu | M | M9, M10 | Multimodal trigger expressions, overlay menu. v0.5. |
| M12 | Adaptive control | M | M11 | Per-user tuning suggestions from lab data. Optional. |
| M13 | Intent layer | M | M11 | Natural language to registry actions. Optional. |
| M14 | Alternative sensors spike | M | M11 | One non-camera source feeding triggers. Research only. |
| M15 | Android | XL | M7 | Separate native app. Own plan. |

### 15.2 Gates

Gate G0, stack freeze (after M1). Pass when: the spike measured capture, tracking and software latency on your machine with at least two camera backends, the budget numbers in section 9.1 are replaced with measured ones, the packaging approach (PyInstaller with Tauri) built and ran on a clean Windows account, handedness and colour order conventions are written down, and five people have seen the spike. Then ADR 0001 changes from proposed to accepted, or the stack changes.

M1 adjustment: the owner passed G0 with the clean-account installation and missing performance measurements deferred, as recorded in [ADR 0003](adr/0003-defer-g0-evidence.md). The clean install remains a release-readiness check, and missing performance measurements remain relevant to G1.

Gate G1, air mouse reliability (after M3). Nothing in M4 onward starts until this passes. The thresholds are my starting values and are not industry standards. Change them only through an ADR with data.

| Check | Threshold |
|---|---|
| Click accuracy, Lab targets task, 48 px targets at 1080p | At least 95 percent hit on the first pinch, median under 2.5 s per target after a 10 minute warm-up |
| Unintended clicks, Lab hover task and 30 minutes of mixed use | Zero in the hover task, at most one in 30 minutes of mixed use |
| Drag and drop, ten tasks (icon to folder, title-bar drag, text selection) | At least nine complete, none dropped halfway |
| Rest jitter, hand held still for 10 s | Peak-to-peak under 4 px |
| Latency | Software p95 under 40 ms, slow-motion motion-to-cursor median under 100 ms |
| Tracking loss, 20 exits and re-entries | Zero stuck buttons, zero jumps over 100 px on re-entry |
| Stability, 60 minute run | No crash, memory growth under 50 MB, CPU steady |
| Other people | Two more people pass the first three checks after a five minute introduction |
| Lighting | First check passes at 85 percent or better in three conditions: daylight, a desk lamp at night, a bright window behind the user |

If G1 fails, the next step is tuning and redesign inside M3. It is never "move on and fix later".

Gate G2, release (after M7). Pass when: the full test matrix in section 16 is green, a clean install, upgrade and uninstall leave no processes or files behind, a network capture during a 30 minute session shows no outbound connections from the engine, no image files appear in temp or app data folders, the installer is signed or the SmartScreen warning is documented honestly, and the privacy page matches the code.

### 15.3 Milestone detail

M0 Bootstrap. Create the repo from the kit. Install tools (`just doctor` lists what is missing). Create the engine, desktop and contracts skeletons with one passing test each. Set up CI. Write `docs/licenses.md`. Learning: Git, environments, build tools.

M1 Technical spike. Throwaway code on a `spike/` branch, not merged. Steps: enumerate cameras; open with DirectShow and Media Foundation; compare resolution, fps, MJPG and dim-light behaviour; run the hand landmarker in video mode on the newest frame and in live-stream mode; draw landmarks; map the anchor to the screen and move the cursor with `SendInput`; stamp times and print percentiles; sample CPU and memory; check handedness and colour order; PyInstaller build and a Tauri sidecar hello-world on a clean account (this is the riskiest packaging unknown). Output: `docs/benchmarks/` entries and ADR 0001 updated.

M2 Engine core. Real structure from section 6.5: `core`, `capture`, `tracking`, `features`, metrics, record and replay, fake platform, the JSON-lines server with `engine.hello`, `gesture_mode.start` and `stop`, and `diagnostics.get`. A trigger and binding skeleton with one hard-coded recognizer and one action, to prove the pipeline end to end. Contract generation working.

M3 Air mouse, in four steps with a lab run after each.
- M3a Pointing: anchor, mapping modes, One Euro filter, calibration, per-monitor DPI, multi-monitor.
- M3b Clicking: pinch detector, arming, rewind, deferred press, left, right and middle click, double click.
- M3c Dragging and scrolling: drag state, loss grace, stuck-button watchdog, panic stop, clutch, scroll mode.
- M3d Reliability: lab tasks as a console tool or minimal UI, run G1, fix, run again. Output interpolation only if needed.

M4 Gesture engine and actions. Features beyond the pointer set, static pose rules, swipes with refractory logic, trigger output, action registry with schema validation and risk policy, system actions (media, volume, windows, screenshot, lock, launch registered app, key combos), cooldowns and rate limits. Replay tests against recorded sessions.

M5 Desktop shell. Tauri project, React app, engine supervisor and relay, tray, global hotkeys, overlay indicator, dashboard with preview and landmark overlay, settings screens for camera and pointer, the Air Mouse Lab as a real screen, panic stop, session lock handling. The first-run flow.

M6 Persistence and bindings. SQLite and migrations, settings, bindings CRUD and editor, trigger picker, action picker with risk badges, test button, basic workflows (step list), import and export of bindings, action audit log.

M7 Packaging and beta. PyInstaller build, Tauri NSIS installer, per-user install, version resource on the sidecar, installer hook to stop a running engine before upgrading, signing path, updater with its own signing key, `winget` manifest, README, privacy page, known limitations page, issue templates. Release v0.1.0 as a public beta.

M8 to M15 are planned in detail when you get there, using the same pattern. Their prompts in section 22 are starting points.

### 15.4 Why this order

Your brief put voice before the full desktop application. I moved voice later because Windows already offers voice typing and an on-device voice control feature, so voice alone is not what makes EASY-WORK different, and it carries the most schedule risk (model choice, latency, accuracy). The shell moves before profiles because the Air Mouse Lab needs a screen and because users cannot try anything without one.

## 16. Testing strategy

| Layer | What | Tools |
|---|---|---|
| Unit | Features, filters, pinch detector, state machine transitions, trigger expressions, action schema validation, risk policy | `pytest`, `hypothesis` for filters and hysteresis properties |
| Replay | Recorded landmark sessions through the pointer and recognizers with a fake clock. Golden outputs checked in. | Fixtures in `engine/tests/fixtures/sessions/` |
| Integration | Engine started over the real protocol with a fake camera and fake injector, every method and event validated against the schema | `pytest`, schema validation |
| Injection | A small test window records the mouse events it receives. Checks coordinates at 100, 125 and 150 percent scaling and on two monitors, clicks, drags, wheel. | A test harness app, run locally and on a Windows runner |
| UI | Component tests and flow tests | `vitest`, Testing Library; a few end-to-end checks later |
| Real-world gesture sessions | Scripted sessions with at least three people, three lighting conditions, two distances, two hand sizes. Results per gesture: precision and recall, and false triggers per hour of idle use. | A recorder in the lab, a results sheet in `docs/benchmarks/` |
| Performance | Section 9 benchmarks, run on every milestone exit and before releases | `tools/bench` |
| Soak | Two hours with gesture mode on, memory and handle counts sampled | `psutil` script |
| Compatibility | Windows 10 22H2 and Windows 11, three or more webcams (built-in, USB 720p, USB 1080p), 100, 125 and 150 percent scaling, one and two monitors | Manual matrix in `docs/benchmarks/` |
| Privacy | No outbound connections, no listening ports, no image files written, camera released on every stop path | Firewall or `netstat` checks, folder scans, scripted |
| Installer | Clean VM: install, run, upgrade, uninstall. No leftover processes or folders. | Manual script, then automated if possible |
| Accessibility | Keyboard-only walkthrough, screen-reader labels, contrast check | Manual plus lint rules |

CI runs lint, type checks, unit, replay and integration tests on `windows-latest`. Camera tests are local only. Every bug found in real use becomes a replay fixture when it can be.

## 17. Deployment strategy

1. Build the engine with PyInstaller (`--onedir` first, with a Windows version resource), output to `apps/desktop/src-tauri/binaries/` with the target-triple suffix Tauri expects. Confirm in M1 how the `_internal` folder ships (as a Tauri resource) and whether the engine finds it after install.
2. Build the app with `tauri build` and the NSIS target, per-user install so it needs no administrator prompt.
3. Add installer hooks that stop any running engine before files are replaced. A known Tauri issue report describes the sidecar not being replaced on a same-version reinstall when the process is still running or the file has no version resource.
4. Sign. As of the sources I read, Microsoft's Artifact Signing (formerly Trusted Signing) costs about 10 US dollars a month for the basic tier, individuals can only use it in the USA and Canada, and organizations in the USA, Canada, the EU and the UK can. Otherwise an OV code-signing certificate from a certificate authority runs roughly 150 to 500 US dollars a year depending on the source. If the project is open source, SignPath Foundation offers free signing to qualifying projects. Microsoft's table says both paid options build SmartScreen reputation over time, so early releases can still show a warning. Check eligibility for your country at M7.
5. Updates: the Tauri updater with its own signature key (separate from the code-signing certificate), a JSON manifest on GitHub Releases, key kept offline.
6. Release flow: tag, GitHub Actions builds, signs, uploads artifacts and hashes, then a winget manifest update.
7. Optional: Microsoft Store packaging, evaluated after v0.1.
8. Crash reports and analytics: none in v0.1. If added later, opt-in, in the shell, with no camera or audio data.

## 18. Risks and limitations

| Risk | Kind | Likelihood and impact | Mitigation |
|---|---|---|---|
| Cursor feel never gets good enough | Technical | Medium, fatal | Gate G1, lab, record and replay, no feature work until it passes |
| Accidental clicks and triggers | Technical | High, serious | Hysteresis, arming, deferred press, cooldowns, risk policy, false-trigger test |
| Low light drops fps | Technical | High | Detect and warn, test three lighting conditions, exposure experiments |
| Python bundle is large and starts slowly | Technical | Medium | `onedir`, lazy imports, measure at M1 |
| MediaPipe wheel or Python version mismatch | Technical | Medium | Pin Python 3.12, `just doctor`, test on a clean machine |
| Injected input blocked on elevated windows | OS | Certain | Tell the user. Consider UI access later, which needs signing and a protected install folder. |
| DPI or multi-monitor coordinate errors | OS | Medium | Per-monitor DPI manifest, injection tests at 100, 125, 150 percent |
| Antivirus flags a signed or unsigned build | OS | Medium | Signing, no hooks, no injection into other processes, vendor submissions |
| Camera permission or driver quirks | OS | High | First-run checks, backend choice, clear error states |
| Sidecar not replaced on upgrade | Packaging | Medium | Installer hook, version resource, upgrade test in the gate |
| User distrusts camera apps | Privacy | High | Camera off by default, indicator, no network, open about data handling |
| Local process abuses the engine | Security | Low | stdio only, no listening port |
| Library license surprise | Licensing | Low | Audit at M0 and before each release |
| Arm fatigue limits usefulness | Usability | High | Design for bursts, clutch pose, elbow support advice, say it plainly |
| Settings too complex | Usability | Medium | Presets, lab with live feedback, sensible defaults |
| Windows adds similar built-in gestures | Market | Low to medium | Stay ahead on bindings, privacy and openness |
| Solo scope creep and burnout | Project | High | Gates, MVP line, optional milestones clearly marked |
| Platform framing without users | Project | Medium | One source until voice, five-person checks at G0 and G1 |

Limitations to state in the docs from the first release: needs decent light, works best with one hand and a supported elbow, cannot control elevated windows or the lock screen, one camera at a time, English only for voice at first.

## 19. MVP definition

In the first public release (v0.1.0, after M7):

- Air mouse that passes gate G1: move, left click, right click, double click, drag and drop, scroll, clutch, calibration.
- Air Mouse Lab.
- Camera off until enabled, global hotkey and tray, visible indicator, inactivity timeout, panic stop.
- Around six built-in pose and swipe gestures bound by default to media play and pause, volume, window switch, screenshot, and lock. All rebindable in the Bindings editor.
- Basic workflows (a list of actions).
- Settings that actually reach the engine, stored locally.
- Windows 10 and 11 installer, per user.
- Documentation, privacy page, known limitations.

Postponed: per-app profiles (v0.2), custom gesture builder (v0.3), voice (v0.4), combos and radial menu (v0.5), adaptive control, intent layer, alternative sensors, Android, Linux, brightness, multilingual voice.

## 20. Future expansion

### Android

A separate native Kotlin app with its own plan. MediaPipe Tasks has an Android Hand Landmarker, so the model family carries over. The Python engine does not, so the recognition and pointer logic is ported and verified against the same recorded landmark fixtures from section 9.3.

What constrains it, from Google Play's accessibility policy as I read it:

- Controlling other apps needs an Accessibility Service. Apps that are not accessibility tools must show a prominent in-app disclosure, get explicit consent, and complete a Play Console declaration, with a demo video.
- The policy prohibits apps from autonomously initiating, planning and executing actions or decisions. Verified accessibility tools (the `isAccessibilityTool` flag) are exempt when that serves their core purpose of helping people with disabilities. Deterministic, rule-based automation that follows a fixed script written by a human is not prohibited. Fixed bindings look closer to that second case than to autonomous AI, but that is my reading, not Google's.
- Accessibility tools declare their core feature, the users they serve and the disability types (motor, vision, hearing, cognitive or learning, other), and submit a video of the service in use. An air mouse for people with motor disabilities may qualify, and Google decides. A general-purpose gesture launcher is the harder case.
- Background camera use is restricted on recent Android versions and needs a foreground service. Check the exact rules when you start.

Plan an early spike for the service, an overlay cursor, and gesture dispatch before committing.

### Linux and macOS

The `platform` protocols exist so a second implementation is a contained job. On Linux, Wayland blocks synthetic input without portal support, so X11 is the realistic first target. On macOS, input injection needs the Accessibility permission. Both come after Windows is stable.

### Alternative sensors

Each is a source that emits signals into the same trigger and binding pipeline.

- A cheap mmWave presence module or similar to wake gesture mode without the camera running.
- A phone camera as a remote tracker.
- Depth cameras for better pointing.
- Wearable or EMG bands, if hardware you can buy exposes data.

Do one spike (M14) and let it tell you whether a plugin boundary is worth building.

### Advanced AI

- Learned gesture classifier trained from recorded sessions, replacing weak rules.
- Natural-language intent layer: text in, registry action ids and validated parameters out, through the same executor and risk policy. Local small model first, optional cloud later and off by default. Never free text to a shell.
- Adaptive control: suggestions for filter and threshold values from lab results.

# Part B: running the project

## 21. How the workflow runs in Antigravity or Codex

### 21.1 What the kit relies on

I checked the official documentation for both tools. Both read `AGENTS.md`, and both load skills from `.agents/skills/<name>/SKILL.md`, so one set of files serves either.

| Fact | Antigravity | Codex |
|---|---|---|
| Always-on instructions | `AGENTS.md` or `GEMINI.md` in the workspace folder and its parent folders up to the repository root. It does not load rules from subfolders below the workspace folder. Files over 24,000 bytes are truncated. | `AGENTS.md` in the repo root, optional nested ones, and `~/.codex/AGENTS.md` globally. Files closer to the working directory win. |
| Skills | `<workspace>/.agents/skills/<name>/SKILL.md` (the older `.agent/skills` still works). Only `description` is required, `name` defaults to the folder name. The body is preloaded up to 24,000 bytes. 500 lines and a 1,024 character description are recommended bounds from the open skills standard. | `.agents/skills/<name>/SKILL.md` with `name` and `description`. |
| Invoking a skill | Type `/<skill-name>` in the app or CLI, or name the skill in your message. | Skills can be invoked explicitly or chosen implicitly when the task matches the description. I could not confirm the exact explicit syntax, so name the skill in your message, for example "Use the ew-milestone-start skill for M3". |
| Older workflow files | Antigravity has a "Workflows to skills" migration guide, so skills are the direction of travel. I did not find a statement that workflows are formally deprecated. | n/a |

This is why the kit uses skills and not Claude-style slash command files, and why `AGENTS.md` is short: it is loaded on every turn. Detailed material lives in `docs/` and is read on demand.

If your tool version does not show the skills, open the skill's `SKILL.md` and paste its body as your message. Nothing in them depends on a specific tool's features.

### 21.2 One conversation per milestone

Start a new conversation for each milestone step. Long conversations drift. The skills re-read `AGENTS.md`, this plan and `docs/PROGRESS.md` so a fresh start loses nothing.

### 21.3 The loop

1. Start. `ew-milestone-start M3` reads the plan and progress file, checks that the previous gate passed, prints the milestone brief and the concepts you will meet, creates the learning log skeleton, and then stops with a task plan for you to approve.
2. Approve or adjust the plan. Nothing is coded before this.
3. Build in small steps with the milestone prompt from section 22. Ask the agent to explain anything you do not follow. Use `ew-learn <term>` the moment a new concept shows up.
4. Test. `ew-milestone-test` runs `just check` and the milestone's checks and reports a pass or fail table.
5. Hardware checks. You run the camera-dependent steps (`just lab`, `just bench-live`) and paste or save the output. The agent cannot see your webcam or your screen.
6. Finish. `ew-milestone-done M3` verifies the acceptance list, updates `docs/PROGRESS.md`, writes ADRs for the decisions made, writes the learning cards, rebuilds the glossary, and proposes a commit message. It commits only if you tell it to.
7. Read the cards. Ten minutes. Then `ew-quiz M3` when you want to check yourself.

### 21.4 Where you stay in charge

- Approve the plan before code.
- Approve every new dependency. The agent proposes the package, license and why.
- Run anything that moves your real mouse or opens your camera. Injection tests and gesture mode inject real input. The agent must not start them on its own, because a bug can fight you for the cursor.
- Review ADRs. They are short and they are the record of why things are the way they are.
- Decide when a gate has passed. The agent reports numbers, you judge.

### 21.5 Working tips for these tools

- Give the agent real error text and real numbers, not descriptions.
- Ask for the smallest change that makes the next test pass.
- When the agent claims an API or version, ask it to cite the official page. Both Gemini and GPT models can state outdated API details with confidence.
- Keep the terminal approval setting on for installs and for anything that writes outside the repo.

## 22. Milestone prompts

Paste the prompt after the plan from `ew-milestone-start` is approved. Each prompt assumes the agent has read `AGENTS.md` and the sections named in it. Replace nothing in them unless your situation changed.

### M0 Bootstrap

```text
Milestone M0: Bootstrap.
Read: AGENTS.md, docs/MASTER-PLAN.md sections 5, 13, 16 and 21.
Goal: a repo skeleton where `just doctor` and `just check` pass.
Build:
- engine/ Python package `easywork` with pyproject.toml (Python 3.12, uv), src layout, one passing pytest, ruff and pyright configured.
- apps/desktop/ Tauri 2 plus React plus TypeScript (strict) skeleton that opens a window, with vitest configured and one passing test.
- contracts/ folder and tools/gen_contracts.py stub.
- tools/doctor.py already exists: extend it only if a check is missing.
- tools/fetch_models.py already exists: run it and commit models/models.lock.json with the real hash.
- .github/workflows/ci.yml on windows-latest running `just check`.
- docs/licenses.md filled from the license audit table: verify each license from the project's own repository and record the source URL.
Before adding any dependency, tell me the package, version, license and why. Check the latest stable version from the official source, do not guess.
Do not write any camera, pointer or UI feature code.
Acceptance: `just doctor` reports every tool, `just check` is green locally and in CI, licenses.md has a source URL per row.
Finish: ew-milestone-test, then ew-milestone-done M0.
```

### M1 Technical spike

```text
Milestone M1: Technical spike. Throwaway code on a branch named spike/m1. It is never merged.
Read: AGENTS.md, docs/MASTER-PLAN.md sections 4, 5, 8.1, 9 and 17.
Goal: real numbers for my machine so the stack decision rests on data.
Build small scripts under tools/spike/, one question per script:
1. List cameras. Open with DirectShow and with Media Foundation. For each, try 640x480 and 1280x720, MJPG and default. Report the fps you actually get, in normal and dim light.
2. Hand Landmarker in video mode on the newest frame and in live-stream mode. Report per-frame time percentiles (p50, p95, p99) over 60 seconds.
3. Draw landmarks, and print which handedness label appears for my right hand with and without flipping the frame. Record the colour order MediaPipe needs.
4. Map the index knuckle midpoint to screen coordinates and move the cursor with SendInput (ctypes, per-monitor DPI aware). Run it only after telling me, and let me run it.
5. Stamp t_grab, t_done, t_out per frame and print p50, p95, p99 for tracking time, pointer time and software latency. Sample CPU and RSS once a second.
6. A PyInstaller --onedir build of a hello-world engine that prints JSON lines, and a Tauri sidecar hello-world that spawns it. Test on a second Windows account. Report startup time and installer size.
Write results to docs/benchmarks/ using the template there. Then propose edits to ADR 0001 and to the budget table in section 9.1.
Do not build structure for later. Quick and honest beats tidy.
Acceptance: every number in section 9.1 has a measured counterpart, and gate G0 in section 15.2 can be judged from the files.
Finish: ew-milestone-done M1 (it writes the learning cards and the ADR).
```

### M2 Engine core

```text
Milestone M2: Engine core.
Read: AGENTS.md, docs/MASTER-PLAN.md sections 6, 7, 9.3, 14 and the M1 benchmark files.
Goal: the real engine skeleton with measurement built in.
Build:
- core (clock, config models, metrics ring buffer with percentiles, error codes), capture (device list, open, single-slot latest-frame mailbox), tracking (Hand Landmarker wrapper, model hash check against models/models.lock.json), features (palm size, finger extension, pinch ratios).
- platform/base protocols, platform/fake, platform/windows with a first InputInjector over SendInput (move, button, wheel) and the DPI-aware manifest.
- Record and replay of landmark sessions as JSON lines with a fake clock, plus `just record` and `just replay`.
- ipc: JSON-lines server with engine.hello, gesture_mode.start/stop, diagnostics.get, preview.subscribe. Pydantic models, tools/gen_contracts.py producing JSON Schema and TypeScript types.
- A trigger and binding skeleton: one hard-coded recognizer (open palm), one action (media.play_pause) behind the registry, resolved by a minimal binding engine.
Rules: the pointer path must not touch the binding engine, the database or the logger at info level. Tests must run without a camera.
Acceptance: unit, replay and contract tests pass; a 60 second live run prints the three latency stamps; the engine exits cleanly and releases the camera on stop, on error and on stdin close.
Finish: ew-milestone-test, ew-bench core-pipeline, ew-milestone-done M2.
```

### M3 Air mouse (run as four sub-steps, a lab check after each)

```text
Milestone M3a: Pointing.
Read: AGENTS.md, docs/MASTER-PLAN.md sections 8.2, 9 and 12.4.
Build the pointer module: anchor selection (knuckle midpoint and index tip), absolute and relative-with-clutch mapping, active region with four-corner calibration, multi-monitor virtual desktop coordinates, One Euro filter with the real inter-frame dt, hold-still and fast-sweep measurements in a console lab (`just lab`).
Tests: property tests for the filter (a still input stays still, a step converges), replay tests for mapping, injection test window for coordinates at 100, 125 and 150 percent scaling.
Acceptance: rest jitter under the section 9.1 target, no cursor jump on clutch resume, correct position on two monitors. Report numbers; I will judge.

Milestone M3b: Clicking.
Build: PinchDetector with hysteresis, arming with reduced gain, anchor history and rewind, deferred press (and the immediate-press variant behind a setting), left, right and middle click, double click using the OS double-click time and rectangle.
Tests: state machine tests for every arrow in the section 8.2 diagram, hysteresis properties, replay tests with recorded pinch sessions including slow, fast and sloppy pinches.
Acceptance: targets task and hover task from the lab meet the G1 thresholds on my machine.

Milestone M3c: Dragging and scrolling.
Build: drag state with threshold and hold time, loss grace, stuck-button watchdog (engine side), panic stop, release on stop/error/exit, clutch pose, scroll mode with dead zone and curve.
Tests: simulate hand loss at every state, assert no button is ever left down; fuzz the observation stream with random drops.
Acceptance: drag task and tracking-loss task meet G1.

Milestone M3d: Reliability.
Build whatever the failed G1 checks demand. Add output interpolation only if the lab shows steppy motion and a measurement says it helps. Run the whole G1 table, record every number in docs/benchmarks/, and list which checks pass and fail.
Do not start anything outside the pointer module in M3d.
```

For all M3 steps: finish with `ew-milestone-test`, then `ew-milestone-done M3` only when the full G1 table passes.

### M4 Gesture engine and actions

```text
Milestone M4: Gesture engine and actions.
Read: AGENTS.md, docs/MASTER-PLAN.md sections 6.3, 8.3, 8.4, 8.7, 10.4 and 14.
Prerequisite: gate G1 passed (docs/PROGRESS.md). Stop if it has not.
Build: static pose rules (open palm, fist, point, two-finger, three-finger, thumbs up) with hold frames; swipe recognition from a sliding window with a refractory period; trigger emission; action registry with parameter schemas, risk levels and handlers for media keys, volume step, window switch (Alt+Tab with held-key handling), virtual desktop switch, screenshot, lock, registered-app launch, key combos from an allowed list; cooldown and rate limiting in the binding engine; default bindings.
Tests: replay fixtures per pose and swipe, including the return-stroke case; schema rejection tests for every action; risk policy tests (a confirm-level action never runs without confirmation).
Acceptance: on recorded sessions of ten minutes of ordinary desk work, zero triggers fire; each built-in gesture fires on at least 90 percent of deliberate attempts in the lab.
```

### M5 Desktop shell

```text
Milestone M5: Desktop shell.
Read: AGENTS.md, docs/MASTER-PLAN.md sections 6.2, 7.2, 10.1, 12 and 14.3 to 14.6.
Build: Tauri engine supervisor (spawn, restart with backoff, relay, release mouse buttons when the engine exits), tray, global activation and panic hotkeys, camera and mic indicator overlay window (always on top, click-through, no focus), stop on session lock and sleep, React app with dashboard, live preview with landmark overlay, camera and pointer settings, Air Mouse Lab screen implementing all six tasks, first-run flow, design tokens with dark and light themes.
UI rules: 44 px minimum targets, keyboard accessible, labelled controls.
Tests: component tests, a protocol client test against the fake engine, a manual checklist for tray, hotkeys and overlay.
Acceptance: I can complete the first-run flow and the lab using only the air mouse; the indicator is correct on start, stop, timeout, crash and lock.
```

### M6 Persistence and bindings

```text
Milestone M6: Persistence and bindings.
Read: AGENTS.md, docs/MASTER-PLAN.md sections 11, 12.2, 14.3 and 10.4.
Build: SQLite storage with numbered migrations from the schema in section 11, settings persistence, bindings CRUD and the Bindings screen (trigger picker with a "listen" mode, action picker with risk badges, test button, conflict warnings), basic workflows (step list editor, run, dry run), profile export and import with a review step, action audit log.
Tests: migration tests from empty and from the previous version, constraint tests (the binding target check), import rejection tests (unknown action ids, oversized files), UI tests for the editor.
Acceptance: a binding created in the UI survives a restart and fires; a malformed import is rejected with a readable message.
```

### M7 Packaging and public beta

```text
Milestone M7: Packaging and public beta.
Read: AGENTS.md, docs/MASTER-PLAN.md sections 15.2 (gate G2), 16, 17 and 18.
Build: PyInstaller build with version resource, sidecar wiring in Tauri, NSIS per-user installer, installer hook to stop a running engine before upgrade, updater with its own key and a manifest on GitHub Releases, CI release workflow, winget manifest draft, README, privacy page, known limitations page, issue templates.
Do not choose a signing route yourself. Present the options with current prices and eligibility from the official pages and stop for my decision.
Tests: the installer checks in section 16 on a clean Windows account or VM; the privacy checks (no outbound connections, no listening ports, no image files).
Acceptance: gate G2 passes. Tag v0.1.0 only when I say so.
```

### M8 to M15 starting prompts

```text
M8 App profiles. Read sections 7.4, 11 and 12.2. Add a SetWinEventHook foreground watcher, exe name resolution including UWP apps, profile resolution by app matches and priority, per-profile pointer overrides, the Profiles screen. Test with recorded context sequences.

M9 Custom gesture builder. Read sections 7.5 and 8.5. Static template matching and dynamic trajectory matching, threshold from samples, the false-trigger test against a stored idle session, the wizard UI. Acceptance: a gesture recorded from five samples fires on at least 90 percent of attempts and zero times in ten minutes of idle replay.

M10 Voice. Read sections 4.6, 10 and 12.2. Worker process, VAD, local model, dictation mode and command mode kept separate, text injection by Unicode SendInput with a paste fallback, `voice.phrase.*` triggers feeding the normal bindings. Benchmark time-to-text for a 5 second utterance on my CPU before choosing the model size.

M11 Combos and radial menu. Read sections 6.3 and 11.3. Implement all_within_ms and seq trigger expressions with time windows, an overlay radial menu that does not steal focus or move the cursor, and the Bindings editor support for combos.

M12 Adaptive control. Use lab history to suggest filter and threshold values. Optional.

M13 Intent layer. Natural language to registry action ids and validated parameters only. No shell, no free text, risk policy applies. Optional, off by default.

M14 Alternative sensors spike. One non-camera source emitting signals into the trigger pipeline. Write findings and an ADR on whether a plugin boundary is worth building.

M15 Android. Separate repository and plan. Start with a spike of an Accessibility Service, an overlay cursor and gesture dispatch, and read the current Play policy before building more.
```

## 23. The learning workflow

### 23.1 What it is

After each milestone you get a short set of cards on the concepts and technologies that milestone used. They are for the basics: what it is, what it does, how it works in simple terms, why it was chosen, and a couple of plain questions with short answers. They are not exam questions and they are not deep dives.

Cards live in `docs/learning/M<nn>-<slug>.md`. A script builds `docs/learning/INDEX.md` and `docs/learning/GLOSSARY.md` from them.

### 23.2 Card format

Each card is a level-2 heading followed by fixed lines. `tools/learn.py check` enforces the shape.

```text
## One Euro filter
id: one-euro-filter
tags: smoothing, signal-processing

What is it?
A filter that smooths a noisy signal and adjusts how much it smooths based on how fast the signal is moving.

What does it do in this project?
It steadies the cursor when your hand is slow and lets it follow quickly when your hand moves fast.

How does it work?
It estimates the speed of the signal, then raises or lowers its cutoff frequency with that speed. Low cutoff means heavy smoothing, high cutoff means light smoothing.

Why this and not something else?
A fixed smoothing amount either leaves jitter or adds lag. This one trades between the two automatically.

Where to look: engine/src/easywork/pointer/filters.py

Quick check
Q: What problem does it solve?
A: Jitter when the hand is still without lag when the hand moves.
Q: Which two numbers do you tune?
A: min_cutoff for jitter, beta for lag.

Sources: https://gery.casiez.net/1euro/
```

Rules for writing cards: plain sentences, under about 80 words per section, one idea per card, a real source URL, and honest wording where something is uncertain ("as far as I know", "check the docs"). The agent must check version-specific claims against official documentation, not memory.

### 23.3 The loop

1. `ew-milestone-start Mn` creates the log file with the milestone's concept list as empty cards marked todo.
2. While you build, `ew-learn <term>` adds a card the moment something new appears.
3. `ew-milestone-done Mn` calls `ew-learn-log`, which finds anything new in the diff (new dependencies, new modules, new Windows APIs) and fills every card, then runs `just learn-check` and `just learn-index`.
4. You read the new cards.
5. `ew-quiz Mn` asks five basic questions, one at a time, and records what you reviewed. `just learn-due` lists cards you have not looked at in a week.

### 23.4 Concepts per milestone

These are the starting lists. The agent adds anything else the milestone actually used.

| Milestone | Concepts |
|---|---|
| M0 | Git and branches, monorepo, Python virtual environment, uv, pyproject.toml, Node and pnpm, Rust and cargo, just (task runner), linting and formatting, unit tests with pytest, continuous integration, GitHub Actions |
| M1 | Webcam capture with OpenCV, DirectShow and Media Foundation, MJPG and raw frames, frame rate and exposure, MediaPipe Hand Landmarker, the 21 hand landmarks, normalized coordinates, running modes, latency and throughput, percentiles, monotonic clock, threads and the GIL, profiling, PyInstaller, sidecar process, WebView2 |
| M2 | Latest-frame mailbox, producer and consumer, dataclass, typing Protocol, Pydantic, JSON Schema, JSON lines, stdin and stdout IPC, record and replay, test doubles, fake clock |
| M3 | One Euro filter, low-pass filter, hysteresis, state machine, DPI awareness, virtual desktop coordinates, SendInput, ctypes and the Win32 API, double-click time, absolute and relative pointing, Fitts's law, debouncing, the stuck-button problem, calibration |
| M4 | Geometric features, normalization by palm size, rule-based classification, sliding window, refractory period, virtual-key codes, action registry, schema validation, risk policy, rate limiting |
| M5 | Tauri, the parts of Rust used here, WebView2, React components and state and hooks, TypeScript, Vite, Zustand, Tailwind, tray icon, global shortcut, overlay window, Tauri capabilities, IPC relay |
| M6 | SQLite, WAL mode, schema and migrations, foreign keys, JSON in SQLite, CRUD, input validation, import and export, audit log, trigger expression trees |
| M7 | Installer types (NSIS, MSI, MSIX), code signing, SmartScreen reputation, semantic versioning, signed auto-update, winget, release pipelines, privacy policy basics |
| M8 | Windows event hooks, process and executable names, UWP and ApplicationFrameHost, rule priority and resolution |
| M9 | Feature vectors, nearest-neighbour matching, thresholds from a distribution, resampling, dynamic time warping, false positives and negatives, precision and recall |
| M10 | Speech recognition basics, Whisper, quantization, voice activity detection, streaming and chunked decoding, process isolation, Unicode text injection and the clipboard, command grammars |
| M11 | Time-window trigger logic, click-through overlay windows, radial menu geometry |
| M12 | Personalization and tuning from usage data |
| M13 | Language models as interpreters, structured output, tool calling, prompt injection |
| M14 | Presence sensing, mmWave sensors, serial communication |
| M15 | Kotlin, AccessibilityService, foreground services, Android permissions, Play policy |

### 23.5 Reviewing

`just learn-due` and `ew-quiz` use `docs/learning/.state.json`, which stores the last review date per card. There is no scoring pressure. If you answer wrongly the quiz shows the card's answer and moves on.

## 24. Command reference

### 24.1 Skills

| Skill | Use it when | What it does |
|---|---|---|
| `ew-milestone-start` | Beginning a milestone, as `ew-milestone-start M3` | Preflight, brief, learning skeleton, task plan, then stops for approval |
| `ew-milestone-test` | Any time, and before finishing | Runs the checks and reports a pass or fail table |
| `ew-milestone-done` | You think the milestone is complete | Verifies acceptance, updates progress, writes ADRs and cards, proposes a commit |
| `ew-learn` | A new concept just appeared, as `ew-learn SendInput` | Adds one verified card to the current milestone log |
| `ew-learn-log` | Rebuilding all cards for a milestone | Fills cards from the concept list and the diff |
| `ew-quiz` | You want to review, as `ew-quiz M3` or `ew-quiz all` | Five basic questions, one at a time |
| `ew-adr` | A decision was made | Creates an ADR with context, options, decision, consequences |
| `ew-bench` | After a perf-relevant change | Runs a benchmark and writes a dated file to `docs/benchmarks/` |
| `ew-spike` | Exploring something risky | Creates a throwaway branch with rules and a findings file |
| `ew-status` | Start of a session | Shows milestone, gates, open decisions, next action |

In Antigravity type them with a slash, for example `/ew-milestone-start M3`. In Codex, name them in your message.

### 24.2 `just` recipes

Install `just` first (`winget install --id Casey.Just --exact` on Windows). Recipes for code that does not exist yet fail until their milestone lands.

| Recipe | Does |
|---|---|
| `just` | Lists recipes |
| `just doctor` | Checks required tools and prints versions |
| `just setup` | Installs engine and UI dependencies and fetches models |
| `just check` | Lint, type check and tests for everything |
| `just test` | Engine and UI tests |
| `just lint`, `just fmt` | Static checks and formatting |
| `just engine` | Runs the engine on stdio for manual testing |
| `just dev` | Runs the desktop app in development mode |
| `just lab` | Air Mouse Lab (console version until M5). Moves your real cursor, run it yourself. |
| `just record`, `just replay` | Record a landmark session, replay one through the pointer and recognizers |
| `just bench`, `just bench-live` | Replay-based and camera-based benchmarks |
| `just schema` | Regenerates contracts |
| `just build-engine`, `just build-app` | Packaging steps |
| `just learn-new`, `just learn-check`, `just learn-index`, `just learn-due` | Learning log tooling |

### 24.3 `tools/learn.py`

Standard library only. `new` creates a milestone log from the template, `check` validates every card, `index` rebuilds `INDEX.md` and `GLOSSARY.md`, `due` lists cards not reviewed in N days, `mark` records a review.

## 25. Open questions, unverified items and first steps

### 25.1 What I could not confirm

- The Windows wheel situation for MediaPipe on Python 3.12 and newer. I saw conflicting information. M0 tests it.
- Whether Tauri's `externalBin` plus a PyInstaller `--onedir` folder works cleanly after install. M1 tests it.
- The exact Hand Landmarker model file URL and license. `tools/fetch_models.py` uses the URL I know from the MediaPipe documentation and pins the hash on first download, so check the model card.
- Licenses marked "unverified" in section 5.
- Whether the MediaPipe Python package can use a GPU delegate on Windows.
- Every performance number. They are all targets until M1.
- The exact syntax Codex uses to invoke a skill explicitly.
- Android background camera rules and the current Play review process.
- Anything about commercial gesture-control products. I did not survey them.
- Name availability for "EASY-WORK".

### 25.2 Questions that change the plan

1. What are your laptop's CPU, RAM, Windows version and camera model? M1 numbers depend on it, and the camera decides how good "good" can be.
2. Do you want this open source, open core, or closed? It affects signing (section 17) and where you ask for help.
3. Can you find two or three people for G1 and five for the early look at G0? The gates assume yes.
4. Which agent will you start with, Antigravity or Codex? The kit works with both, but pick one for M0 and M1 so the habits settle.

### 25.3 First steps

1. Create a new folder and a git repo, copy the kit into it, and open it as the workspace in your tool.
2. Run `just doctor` and install whatever it reports missing.
3. Start a new conversation and say: "Use the ew-milestone-start skill for M0."

## Sources

- [MediaPipe Hand Landmarker guide for Python](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker/python)
- [MediaPipe Tasks overview](https://developers.google.com/edge/mediapipe/solutions)
- [mediapipe on PyPI](https://pypi.org/project/mediapipe)
- [Tauri: embedding external binaries](https://v2.tauri.app/develop/sidecar)
- [Tauri issue 15134: NSIS sidecar not replaced on reinstall](https://github.com/tauri-apps/tauri/issues/15134)
- [gesture-guard (a Tauri plus Python sidecar project)](https://github.com/PavanB9/gesture-guard)
- [Ctrl-Air-Space](https://github.com/andrew-zhan139/Ctrl-Air-Space)
- [Project Gameface announcement](https://blog.google/technology/ai/google-project-gameface/)
- [Project Gameface technical write-up](https://developers.googleblog.com/en/project-gameface-makes-gaming-accessible-to-everyone/)
- [Windows speech and privacy (device-based and online recognition)](https://support.microsoft.com/en-us/help/4468250/)
- [Voice access FAQ](https://support.microsoft.com/en-us/accessibility/windows/voice-access/voice-access-frequently-asked-questions-faqs)
- [Voice access update history](https://support.microsoft.com/en-gb/accessibility/windows/voice-access/history-of-voice-access-updates)
- [faster-whisper](https://github.com/systran/faster-whisper)
- [faster-whisper, whisper.cpp and WhisperX compared](https://dev.to/jovan_chan_9500711396d4e6/faster-whisper-vs-whispercpp-vs-whisperx-2026-o29)
- [Windows code signing options](https://learn.microsoft.com/windows/apps/package-and-deploy/code-signing-options)
- [Artifact Signing FAQ](https://learn.microsoft.com/en-us/azure/artifact-signing/faq)
- [Google Play: use of the AccessibilityService API](https://support.google.com/googleplay/android-developer/answer/10964491)
- [Antigravity rules](https://antigravity.google/docs/rules-workflows)
- [Antigravity skills](https://antigravity.google/docs/skills)
- [Antigravity: migrate from workflows to skills](https://antigravity.google/docs/migration/workflows-to-skills.md)
- [Codex customization](https://learn.chatgpt.com/docs/customization/overview)
- Casiez, Roussel and Vogel, "1 Euro Filter: A Simple Speed-based Low-pass Filter for Noisy Input in Interactive Systems", CHI 2012 (cited from memory, not fetched in this session)
