 # M1 packaged hello, current account

Date: 2026-12-21
Machine: Intel Core i5-7200U, 8 GB RAM, Windows 10 Pro build 19045.
Power plan: not recorded.
Branch: `spike/m1`; source is uncommitted.
Scenario: PyInstaller 6.22.3 onedir hello-world process on the current Windows account. Five sequential launches send one JSON request and wait for the process to exit. Times include process startup, input, response and exit; they are not pure startup times.

- Round-trip times: 451.85, 121.21, 128.78, 118.22 and 122.62 ms.
- Bundle size on disk: 19,516,551 bytes.
- All five responses matched the expected JSON.

These results do not test Tauri, an installer or a clean Windows account. The hello-world does not import MediaPipe or OpenCV, so it is not representative of the final engine bundle size or startup cost.

The isolated Tauri debug build produced an NSIS installer of 9,622,958 bytes. Inspecting its contents showed the sidecar executable and `_internal` directory together. Running the extracted sidecar directly returned the expected JSON, and launching the extracted Tauri app produced the same sidecar response on the current account. This was an extraction test, not an installation or a clean-account test.
