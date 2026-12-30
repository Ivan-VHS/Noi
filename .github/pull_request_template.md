## Change summary

## Verification
- [ ] Build and tests
- [ ] UI/accessibility/visual tests where applicable

## UI / design review (required for visible UI changes)
**Affected screen(s):**
**Design reference / direction:**
**UI tests and CI evidence:**
**Running application screenshot:** attach the real running screen/state, not only a mockup.
**Independent human reviewer:** an APPROVED review from someone other than the author is required on the current PR head.

<!-- DESIGN_REVIEW_CHECKLIST:START -->
- [ ] **DR-01 Contrast and semantic color** reviewed.
- [ ] **DR-02 Visual hierarchy and noise** reviewed.
- [ ] **DR-03 Typography and localization** reviewed.
- [ ] **DR-04 Interaction and accessibility** reviewed.
- [ ] **DR-05 Product states and recovery** reviewed.
- [ ] **DR-06 Motion and reduced-motion behavior** reviewed.
- [ ] **DR-07 Responsive layout and performance** reviewed.
- [ ] **DR-08 Evidence, privacy and trust** reviewed.
<!-- DESIGN_REVIEW_CHECKLIST:END -->

See [DESIGN_REVIEW.md](../DESIGN_REVIEW.md) and [UI_NON_REGRESSION_POLICY_V1.md](../docs/UI_NON_REGRESSION_POLICY_V1.md).

## Ivan-VHS / Infernal Systems review

- [ ] The shared IVAN_VHS_STYLE_MANIFESTO.md and repository SYSTEM_CONTEXT.prompt were followed.
- [ ] Existing subsystem owners and contracts were reused before proposing new modules or parallel implementations.
- [ ] Local architecture, safety, security, license, API/ABI and resource-bound contracts remain intact.
- [ ] Side effects, failure paths, determinism and maturity claims are explicit and supported by evidence.
- [ ] Tests and documentation are synchronized with the affected behavior.
- [ ] User-facing changes preserve hierarchy, contrast, accessibility and the repository's design tokens.
- [ ] No secrets, biometric details or unrelated personal data were added.
