# DAK Anthem — Screen Capture and Media Review Provenance v1

**Owner:** Noi owns offline media review, playback, look-development and raw-pixel inspection. DAK owns the mobile OS, display providers and shell state. A rendered concept is not a captured runtime screenshot.

## Evidence classes

- **Concept:** editorial artwork or generated UI composition; never presented as a live device capture.
- **Host preview:** UI rendered in a desktop/browser test harness; records the host viewport and states that no device kernel/compositor is involved.
- **Device capture:** screenshot or recording captured from a named physical device running a named DAK Anthem build and device profile.
- **Analysis derivative:** crop, grading, annotation or conversion derived from an identified source capture.

## Required provenance

A device capture records the DAK source commit, build ID, device-profile ID and revision, board model/revision, system UI surface, capture timestamp, display mode, viewport dimensions, pixel density, color space and capture method. Sensitive content, notifications, contact data, account identifiers, location and network secrets must be excluded or redacted before sharing.

Analysis derivatives retain the original source hash and list every transform. A reviewed color grade is not proof of OS color management; a visual overlay is not proof of an implemented compositor feature.

## Review checks

- text legibility and scaling at supported densities;
- safe-area and cutout handling;
- contrast, focus, state and semantic color;
- reduced motion and motion-triggering effects;
- portrait/landscape and foldable posture changes;
- touch-target size and screen-reader alternatives;
- loading, empty, unavailable, permission-denied, error and recovery states.

No screenshot may be called an actual Anthem runtime capture without device/build/profile provenance.
