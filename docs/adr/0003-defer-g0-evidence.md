# ADR 0003: Defer two G0 evidence items

Status: accepted
Date: 2026-12-21

## Context

M1 measured the camera and pointer spike on two Windows camera backends and built a Tauri and Python test installer. The installer has not been installed on a clean Windows account, and some performance budget values are based on a single estimate or remain unmeasured. The owner reported showing the spike to five people and said all was good; individual feedback was not recorded.

## Options considered

- Keep the original G0 evidence requirements before any M2 work. For: more evidence before proceeding. Against: a clean account is unavailable and further measurements delay development.
- Allow the owner to judge G0 with the existing M1 evidence and defer the two incomplete evidence items. For: the project can move forward if the owner accepts the risk. Against: packaging and performance uncertainty remains.

## Decision

The owner chose to defer the clean-account installation and missing performance measurements, then passed G0 with these gaps disclosed. The owner chose to keep the stack in ADR 0001 for M2.

## Consequences

The clean-account or clean-machine installation must still be checked for release readiness under G2. The missing performance measurements must be revisited when assessing G1. G1's air-mouse reliability checks remain required before M4 or later. ADR 0001 is accepted for M2, subject to its revisit triggers.

## Revisit when

A clean-account or clean-machine test is available, the missing measurements can be taken, or the results change the proposed stack decision.

## Evidence

See [M1 findings](../spikes/m1.md), [G0 review](../spikes/m1-g0-review.md), [packaging](../benchmarks/2026-12-21-m1-packaged-hello.md), and [motion-to-screen estimate](../benchmarks/2026-12-21-m1-motion-to-screen.md).
