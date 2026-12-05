# Unslop review

Method: unslop by Damir Sokolovsky, CC BY 4.0, commit 620163e, references/signs.md. Reviewed 2026-12-02 on 3 QA screenshots: desktop-home.png, tablet-text-200.png and phone-text-250.png.

## Audit result

Light slop: the screen was designed from a direction, so polish mode applied.

## Signs checked, by group

- Surfaces and color: no gradients, glows, blobs or glass. One accent (spruce #2f5d50) on the U-statistic ray, the primary buttons, the pressed seed and the median tick. Neutrals come from one green-grey ramp. No sign found.
- Type: headings at weight 400 in a slab face, no uppercase tracked labels, figures in Menlo with tabular figures, no italics for emphasis. No sign found.
- Icons: none used; the legend keys are line samples of the rays. No sign found.
- Spacing: values on the 4 px grid (8, 12, 16, 24, 32, 48). Seed buttons share one size and gap. No sign found.
- Copy: no greeting, no exclamation, no hype; the headline is the study's question in its own nouns. No sign found.
- Components: one chart with one highlighted series; no pills, no badges, no stat-card sparklines. No sign found.
- Hero: asymmetric split with one product visual (the angle gauge for a saved seed) and one action. No sign found.
- Visuals: one visual idea, the angle gauge, reused in the bench. No sign found.
- Motion: only the user-started step-through; no load or scroll animation. No sign found.

## Found and fixed

1. Strip chart: the "0" label at the zero line was drawn on top of the "0.000" lower-bound label when the axis started at 0, so the two overlapped. Fixed by drawing the lower-bound label only when it is below 0.
2. Found by QA before the review: headings overflowed the phone width at 250% text, the reduced-motion path left the step-through button visible because a display rule overrode the hidden attribute, and the late-appearing app shifted the footer (CLS 0.15 on mobile). Fixed with heading wrapping, a hidden-attribute rule and a full-height main.

## Not verified

The phone 250% screenshot is 30319 px tall and was viewed only scaled down, so line-level reading at that size rests on the QA checks (no overflow, no squeezed column) rather than on visual inspection.
