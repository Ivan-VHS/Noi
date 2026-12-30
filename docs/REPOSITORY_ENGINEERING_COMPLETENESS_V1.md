# Repository Engineering Completeness Profile — Noi

**Repository:** [Ivan-VHS/Noi](https://github.com/Ivan-VHS/Noi)  
**Profile status:** structural baseline in an integration PR; green CI and domain-specific evidence are required before treating it as adopted.  
**Scope:** Offline-first native video player and look-development workstation with separate UI, playback, codec, renderer and image-look boundaries.

This profile is a machine-checkable map of the repository's entry points, domain directories, evidence ledger, documentation links and validation workflows. It does not claim product features are complete.

## Canonical entry points

- [Project overview](../README.md)
- [Repository engineering rules](../AGENTS.md)
- [Native project CI](../.github/workflows/python-ci.yml)
- [Continuity Doctrine v1](CONTINUITY_DOCTRINE_V1.md)
- [Continuity Evidence Ledger](CONTINUITY_EVIDENCE_LEDGER_V1.json)
- [Ledger validator](../tools/validate_continuity_doctrine.py)
- [Ledger regression tests](../tests/test_continuity_doctrine.py)
- [Machine-readable completeness profile](../repository-completeness.v1.json)
- [Executable profile verifier](../tools/verify_repository_completeness.py)

## Existing implementation stack

Python owns the existing application, validation and test tooling; native playback, rendering and shader integrations keep their established contracts. Audio production, DSP, synthesis, effects and sample authoring remain owned by VentuSample.

The portfolio standard does not authorize adding a new language, runtime, framework or parallel subsystem. Local project contracts, APIs/ABIs, source-of-truth rules, data formats, licensing, safety and deployment boundaries remain authoritative.

## Evidence and maturity

Every C001-C100 control begins as `planned`. Candidate paths are navigation hints only. Promote a control only after the real implementation, the relevant positive and failure-path tests, the exact native verification command and revision-bound CI result have been reviewed.

A successful profile check proves only that the declared paths and links exist. A successful ledger check proves only ledger structure, safe path handling and evidence-reference shape. Neither result certifies product functionality or release readiness.

## Verified automated gates

- [Continuity Doctrine ledger audit](../.github/workflows/continuity-doctrine.yml)
- [Repository completeness audit](../.github/workflows/repository-completeness.yml)
- [Shared style contract](../.github/workflows/ivan-vhs-style-contract.yml)
- [Native project CI](../.github/workflows/python-ci.yml)

## Acceptance procedure

1. Identify the owning module and its authoritative local contract before editing.
2. Update implementation, contracts, configuration, tests and documentation together.
3. Run the narrowest relevant native check, then the project CI and the two structural validators.
4. Review the diff for ownership, API/ABI, licensing, safety, compatibility and source-of-truth drift.
5. Keep controls planned or blocked until executable evidence has passed for the recorded revision.
