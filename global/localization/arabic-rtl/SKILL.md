---
id: "arabic-rtl"
name: "Arabic Right-to-Left (RTL) Layout & Typography"
framework: "general"
version: "1.0.0"
triggers:
  dependency_contains: ["arabic", "rtl", "core"]
  file_patterns: ["**/*"]
conflicts_with: []
tokens_budget: 400
---

# Arabic Right-to-Left (RTL) Layout & Typography

Rules and best practices for developing full Right-to-Left (RTL) applications and handling Arabic text formatting, directionality, and fonts.

## 1. Directionality & Layout Flipping
- Use directional-aware padding and margins:
  - CSS / Web: Use logical properties `margin-inline-start`, `padding-inline-end`, `inset-inline-start` instead of `left`/`right`.
  - Flutter: Use `EdgeInsetsDirectional.fromSTEB(...)` and `AlignmentDirectional.centerStart`.
- Icons with direction (arrows, back buttons, progress indicators) must be mirrored in RTL mode.
- Non-directional icons (search, settings, media play/pause) must NOT be mirrored.

## 2. Arabic Typography & Line Heights
- Arabic scripts require 20-30% more vertical line height (`line-height: 1.6` to `1.8`) to prevent clipping of ascenders, descenders, and diacritics (Tashkeel).
- Use high-legibility Arabic fonts: Cairo, Tajawal, Alexandria, or IBM Plex Sans Arabic.
- Ensure proper fallback fonts: `'Cairo', 'Tajawal', 'Segoe UI', Tahoma, Arial, sans-serif`.
