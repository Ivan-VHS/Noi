# Reaper runtime adoption

Reaper is the mandatory source-language runtime and policy authority for `.ptl`, `.opl`, `.ka`, `.gdr` and `.most`. The shared format contract is maintained in [Reaper](https://github.com/Ivan-VHS/Reaper/blob/main/language/reaper-required-runtime-formats.v1.json).

## Noi's host boundary

Reaper owns workflow semantics, source identity, format routing, diagnostics, capability policy, look-development and delivery orchestration. Noi retains ownership of offline playback, decoding and media analysis through its C++20 and FFmpeg/FFplay providers. General-purpose Reaper code does not run inside playback, decode or frame-deadline callbacks.

## Required routes

| Extension | Adapter | Purpose |
|---|---|---|
| `.ptl` | Pytyliki C11 | Bounded offline frame/statistics workers |
| `.opl` | OPlague | Read-only metadata and receipt inspection |
| `.ka` | Reaper KA | Ukrainian review and look-development workflows |
| `.gdr` | GodRa | Transform and colour-model proof obligations; syntax-only for now |
| `.most` | Reaper MOST | Russian review workflows |

Unknown formats fail closed; no implicit fallback is allowed. Parsed GodRa expressions and sampled media frames are not proofs of universal correctness.

## Verification

```sh
node tools/validate_reaper_runtime_adoption.mjs
node --test tests/reaper-runtime-adoption.test.mjs
```
