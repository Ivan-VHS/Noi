# DAK Shell integration contract

**Repository:** `Ivan-VHS/Noi`
**Status:** scoped integration contract added on the DAK Shell cross-platform feature branch; runtime adapter acceptance remains tied to the evidence listed below.

## Contribution

**Role:** local-media-review-workbench.

**Surface:** Mora launch integration and theme-safe media workspace.

## Exposed capability scope

- Launch metadata for local media review
- Offline-first media/project discovery
- Window sizing and focus regression scenarios

**Platform scope:** Windows, Linux.

**Authority model:** user-selected local media only.

## Verification commands

```sh
reaper app.rpr --self-check
reaper reaper/noi_ecosystem.rpr
reaper reaper/application_core.rpr
```

## Explicit non-goals

- Playback remains owned by Noi/native media providers
- No automatic media upload or telemetry
- No media/DSP engine duplicated in DAK Shell

## Integration rule

DAK Shell consumes only a versioned public contract and a host adapter that has passed its own tests. This document does not claim that an unfinished adapter, platform port, runtime integration or release artifact already exists. Update this contract together with implementation and test evidence when the exposed scope changes.