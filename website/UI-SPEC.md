# UI spec: study site for "The Generative Leap"

Written 2026-12-02, before any site code.

## Audience and job

Readers who know high-dimensional statistics, the professor first. In about one minute they should learn what the paper proves, what this study ran in its place (the paper has no experiments), and how big the measured gap between the two estimators was at one named setting. The site's one job: let a reader pick a real seed from a real setting, see both estimators' errors for it, compare it with a second seed, and export that record with provenance.

## Direction

- Product: a worked check of one theorem's prediction, for a reader who wants to see the numbers behind it.
- Character: exact, quiet, a little hand-drafted.
- World: a geometry drafting sheet. The paper's object is a subspace, and the error metric ||Pi_hat minus Pi_star||_op equals the sine of the largest principal angle between the recovered and true subspaces. Angles, protractors and drafting film are the material.
- Moment: the angle gauge, the only place the accent carries weight.
- Signature: the angle gauge (below), reused on the first screen and in the bench.

## Type pairing

- Headings: Superclarendon (macOS system), falling back to Rockwell, then Georgia. A slab face reads like a drafting title block. Weight 400 to 500 only.
- Text: Charter, falling back to Iowan Old Style, then Georgia.
- Seeds, figures and formulas: Menlo, then ui-monospace, with tabular figures.
- Sizes on a 1.25 scale from 16 px: 13, 16, 20, 25, 32, 40. Body line height 1.55, headings 1.2.

## Palette with contrast

From palette.json (all pairs pass `prt contrast`):

- Light: page #f3f5f2 (drafting film, faint green-grey), raised sheet #ffffff, text #1f2a27 (13.5:1), muted #4a5753 (6.89:1), accent spruce #2f5d50 (6.83:1 on page), naive ray graphite #6a6f6c (5.12:1 on sheet), control border #7d8985 (3.63:1).
- Dark: page #151b19, sheet #1d2522, text #e3eae6 (14.28:1), muted #a7b4af (8.14:1), accent #8cc3b2 (8.78:1), naive ray #9aa19d (5.94:1).
- The accent is used for the U-statistic ray, the primary button, links and focus rings. Nothing else is coloured. Registry claim passed for #2f5d50.

## Spacing

4 px grid: 8, 12, 16, 24, 32, 48, 64. Sheets pad 24, page edges 24 on phone and 32 on desktop. Space inside a group is smaller than between groups.

## Layout archetype

Drafting sheet split. First screen: left column holds the question, the paper's rate in one sentence, our finding with its denominator, the control result and one action (open the seed bench); right column holds one saved seed's angle gauge (d = 30 primary setting, first seed). Then two facing columns: the paper half and our half, each under a heading that names its own setting. Then the seed bench (one application view) with the one measured chart. Then closed disclosures: methods, limits, evidence, sources and licenses. Columns stack below 900 px and under enlarged text.

## Signature visualisation

Angle gauge: a quarter-circle protractor drawn in SVG. For a seed, each estimator's error e becomes a ray at angle arcsin(e) from the baseline; 0 means the recovered subspace equals the true one, a vertical ray means at least one direction is fully missed. Naive ray in graphite with a dashed stroke, U-statistic ray in spruce with a solid stroke, so the two are told apart without colour. The arc between the rays is lightly filled. Degrees are not printed; the errors are printed beside the gauge.

The measured chart: a 30-seed paired-difference strip for the selected setting, one dot per seed at err_naive minus err_ustat, a zero line, and the cell median as a tick. The selected seed's dot is ringed; the compare seed's dot is a square.

## Control states

Buttons and selects at least 44 px tall, 2 px focus ring in the accent with 2 px offset, hover shifts the surface one step, pressed state darker fill, disabled state at muted colour with a not-allowed cursor. Seed list items are buttons with aria-pressed. The step-through button reads "Step through seeds" and "Pause"; a status line says playing, paused or done.

## Motion

Only the user-started step-through: 30 steps at 700 ms, finite, pausable, stops when the tab is hidden. Under reduced motion the button is hidden and a note says the seeds can be stepped by hand. No load animation, no scroll effects.

## Data rule

Every headline number in the static page text comes from claims.json display_values and is checked by `prt gate site`. Per-seed figures in the bench come from results/extension/trials.jsonl through build/project_data.py, which asserts the validator passed and the file hash matches, and build/check_projection.py compares every projected value back.

## Copy tone

Plain sentences, setting named in every heading that carries a number, denominators on every count, no exclamation, no hype, sentence case labels.

## References and the decision each informed

1. The paper's own Section 4 (naive estimator versus U-statistic): decided the bench compares exactly these two estimators and nothing else.
2. The standard identity that the operator-norm distance between two projections of equal rank is the sine of the largest principal angle: decided the angle gauge.
3. Unslop by Damir Sokolovsky (CC BY 4.0, commit 620163e), signs.md: decided one accent, no uppercase tracked labels, weights 400 and 500, one chart.
4. The site-starter infrastructure (loading, Retry, prefs, playback, export): decided the state handling, which is reused unchanged.
5. Drafting title blocks on engineering sheets: decided the slab heading face and the boxed sheet with a thin rule.
