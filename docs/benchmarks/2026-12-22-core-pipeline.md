# M2 synthetic core pipeline

- Date: 2026-12-22 UTC
- Code: working tree on `m2-engine-core`, based on `e72b9a3`; changes uncommitted.
- Machine: Intel i5-7200U, 8 GB RAM, Windows 10 build 19045, as recorded during M1.
- Power plan: Balanced. Plugged-in state was not recorded.
- Scenario: 10,000 synthetic hand observations through feature extraction and open-palm recognition. No camera, model inference, IPC, or OS input.
- Command: `just bench`
- Previous comparable run: none.

Raw output:

```json
{
  "scenario": "synthetic feature extraction and open-palm recognition",
  "samples": 10000,
  "p50_ms": 0.0247,
  "p95_ms": 0.0315,
  "note": "Excludes camera capture, model inference, IPC and operating-system input."
}
```

These values do not measure live tracking latency or cursor response.
