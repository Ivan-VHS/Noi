# DAK executable integration — Noi

**Role:** `offline-media-metadata-review-worker`  
**Target:** `wasm32-wasip1` · **ABI:** `dak-wasi-v1`

## Worker contract

- Input: Local media reference within approved preopened roots
- Input: Review profile and bounded time range
- Output: Media metadata and review notes
- Output: Diagnostic receipt without opening host media devices

## Runtime boundary

- Keep the worker deterministic and limit it to the declared job data.
- Open only explicit host-preopened input/output directories.
- Do not grant networking or direct media-device access to the module.
- Verify the DAKEXE envelope and payload digest before dispatch.

The shared format is implemented in [DAK/formats/dak-exec](https://github.com/Ivan-VHS/DAK/tree/main/formats/dak-exec). This project profile defines the integration target; its WASI worker remains a planned follow-on implementation.
