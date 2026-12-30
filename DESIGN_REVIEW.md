# Design Review Standard

All user-facing interface changes require visual, interaction, accessibility and responsive review.

Reject screens with no clear task hierarchy, walls of equally weighted buttons, oversized empty panels, clipped or unreadable data, inconsistent tokens, inert/fake controls, fabricated progress, color-only status, inaccessible focus/keyboard behavior or no screenshot of the running application.

For visible UI changes, the PR must check all DR-01…DR-08 items, attach a screenshot of the running application, name the affected screen and design reference, link relevant tests, and receive an APPROVED review from a non-author human reviewer on the current PR head. A static mockup is not proof of a working UI. Deletion-only UI cleanup and documentation-only changes do not need a new screenshot.

The `design-review-gate` runs `.github/scripts/ui_quality_gate.py`. It rejects retired Pytyliki workstation paths/fingerprints, requires current-head human reviewer approval and running-application screenshot evidence for visible UI changes.

See [UI_NON_REGRESSION_POLICY_V1.md](docs/UI_NON_REGRESSION_POLICY_V1.md).
