# Repository-wide coding agreement — Noi

> **Shared engineering baseline:** Read [SYSTEM_CONTEXT.prompt](SYSTEM_CONTEXT.prompt) and [IVAN_VHS_STYLE_MANIFESTO.md](IVAN_VHS_STYLE_MANIFESTO.md) alongside this file. This file contains repository-specific rules; the shared context supplies the portfolio-wide workflow and ownership contracts. Preserve this repository's product role, local safety boundaries and authoritative APIs. Where a shared preference conflicts with a local safety, architecture, licensing or compatibility contract, the local contract takes precedence.

## Product scope

Noi is an offline-first video player and look-development workstation. Preserve local operation, native desktop behavior and a clear distinction between the UI, playback backend, codec integration and image-look tools.

## Engineering rules

- Inspect the existing source, architecture and CONTRIBUTING.md before changing playback, rendering, media import or configuration behavior.
- Preserve the documented offline-first path. Network-backed services must remain optional and explicit.
- Treat codec, demuxer, renderer and hardware-acceleration availability as runtime facts. Detect capabilities and report the actual backend; do not infer support from a file extension or configuration option.
- Keep mods bounded and data-only. Do not turn a data manifest into arbitrary code execution or an uncontrolled plugin loader.
- Preserve safe handling of paths, media metadata, untrusted files and resource limits. Make failure and fallback behavior visible.
- Audio production, DSP, synthesis, effects and sample authoring belong to VentuSample. Noi may play media within its documented playback scope but must not grow a separate audio-production engine.
- Prefer reuse of the existing playback and image-processing owners. Add an adapter only for a real integration boundary; do not create parallel media pipelines.
- Use native desktop interfaces and the project's existing build/runtime stack.

## Verification

Follow the exact setup, build, test and release instructions in CONTRIBUTING.md and the current source tree. Run the smallest relevant media/backend tests plus the documented repository checks. Record unavailable codecs, devices and hardware rather than treating them as passed tests.

## Change discipline

Keep changes focused, document compatibility and data-format changes, and update tests and user documentation with behavior. Never claim offline, codec, format or hardware support without evidence from the current implementation.

## Continuity doctrine and implementation evidence (mandatory)

Use [Continuity Doctrine v1](docs/CONTINUITY_DOCTRINE_V1.md) as the cross-cutting engineering baseline and maintain [Continuity Evidence Ledger](docs/CONTINUITY_EVIDENCE_LEDGER_V1.json) as the repository-local control inventory.

For each C001-C100 control:
- map the requirement to the actual domain-owned source, contract, configuration or executable guard;
- identify positive, negative, boundary and failure-path tests that exercise that behavior;
- record the exact repository-native command and CI workflow;
- record the verified revision and the remaining work before changing its maturity status.

A path in candidate_evidence is only a navigation hint, not proof. Keep controls planned or blocked until an implementation and its executable verification are reviewed. A partial or implemented status requires an assigned verification command and reviewed evidence references. A green ledger audit proves only ledger structure and safe references; it does not certify product completeness.

Use only this repository's existing languages, runtimes, compilers and build system. Do not add a language or parallel subsystem for portfolio uniformity. Preserve local ownership, API/ABI, data formats, safety boundaries and source-of-truth rules.

Run:
python -m py_compile tools/validate_continuity_doctrine.py tests/test_continuity_doctrine.py
python -m unittest discover -s tests -p "test_continuity_doctrine.py" -v
python tools/validate_continuity_doctrine.py

 
## Repository completeness profile

Keep [repository-completeness.v1.json](repository-completeness.v1.json) and [the completeness guide](docs/REPOSITORY_ENGINEERING_COMPLETENESS_V1.md) aligned with the real source tree and deployed workflows. The structural verifier is `tools/verify_repository_completeness.py`; run `python tools/verify_repository_completeness.py` after changing paths, documentation links or workflow contracts. Update the profile and its tests in the same change. A passing structural audit is not product-completion evidence.


## Reaper-mandated execution authority v1 (mandatory)

- Reaper is the only admission, policy and dispatch authority for executable foreign-language layers in this repository. Do not directly launch a foreign interpreter, shell, language CLI, plugin or child program outside a verified Reaper dispatch path.
- Foreign-language execution is default-deny. Enable an adapter only after a Reaper dispatcher, bounded frontend, semantic bridge, typed-IR verifier, backend, source maps, differential conformance, explicit capability, operator approval and resource limits are all present and tested.
- The universal foreign dispatcher is not qualified. Keep foreign execution blocked; never use a raw interpreter or shell as a fallback. A catalogue entry, .rpr wrapper or parser check is not execution evidence.
- Reaper owns application/domain policy and orchestration. Preserve this repository's declared native boundary (C++20 media/frame-analysis kernel; FFmpeg/FFplay playback providers and native presentation); native code is allowed only behind a versioned ABI, reviewed adapter and Reaper admission. Do not rewrite qualified native mechanisms merely for language uniformity.
- Preserve JSON/YAML/Markdown/HTML/CSS/SQL/Dockerfile and other interchange artifacts as data or target descriptors. Reaper owns applicable validation, query contracts, generation and orchestration, not destructive extension renaming.
- Keep legacy sources until positive, negative, malformed-input, boundary and differential parity evidence passes. See [Reaper-mandated execution authority](docs/REAPER_MANDATORY_EXECUTION_V1.md) and its executable policy/tests.
