# Module 1 Decision Record — Broad Acoustic-Response Representation

Date: 2026-09-10
Status: design review / provisional

## Scope

Module 1 converts the raw per-channel frequency response derived from Module 0 impulse responses into representations that later Stage-1 logic can use without mistaking narrow comb structure for broad tonal imbalance.

Module 1 does not solve the acoustic reference line, assign correction authority, design EQ, or render FIR filters. It only defines the response representations and the evidence needed to distinguish broad structure from fine structure.

## Required behavior

The representation must:

- preserve broad hills, shelves, and tilts that Stage 1 should be able to identify;
- strongly reduce narrow comb teeth and isolated interference notches;
- preserve a known broad-band error centered near 170 Hz well enough for the later acceptance test;
- behave consistently on a logarithmic frequency axis from 20 Hz to 20 kHz;
- avoid embedding perceptual loudness weighting or a house curve into the physical Stage-1 representation;
- remain deterministic and independently computed for L and R;
- retain enough secondary information for Module 3 to judge whether an apparent event is broad and persistent or merely narrow structure.

## Current specification under review

`PPM_SPEC.yaml` currently records a 70/30 blend of one-sixth-octave-like and one-twelfth-octave-like smoothing.

That rule is an implementation detail rather than a psychoacoustic constant and should not be treated as fixed until Module 1 acceptance tests justify it.

## Mathematical frame

Fractional-octave smoothing is naturally defined on log frequency. Let

`x = log2(f)`

so one octave is one unit of x. A fractional-octave smoothing operator is then a local low-pass operation in x. A Gaussian kernel is a convenient implementation because its bandwidth has the same relative meaning at every center frequency.

For a response in dB, `M(x)`, define

`S_b[M](x) = integral M(u) K_b(x-u) du`

where `K_b` is a normalized Gaussian kernel whose width corresponds to fractional-octave bandwidth `b`.

The exact mapping between the named fractional-octave width and Gaussian sigma must be explicit in implementation and covered by tests rather than inferred from display-software labels.

## Alternatives considered

### A. 70% one-sixth + 30% one-twelfth blend

Pros:
- close to the existing project behavior;
- one-sixth suppresses narrow teeth while one-twelfth restores some localization;
- likely to preserve medium-width low-frequency features.

Cons:
- the 70/30 coefficient is arbitrary;
- the line solver would receive a curve whose effective scale is difficult to interpret;
- fine structure is partly reintroduced directly into the quantity that later drives broad-line solving;
- a single blended curve discards potentially useful information about disagreement between scales.

### B. One-sixth-octave broad curve only

Pros:
- simple and interpretable;
- gives the line solver one clearly defined broad surface;
- suppresses narrow comb structure more strongly than one-twelfth;
- keeps Stage 1 physically focused rather than perceptually weighted.

Cons:
- can smear features that are narrower than the selected broad scale;
- by itself provides no measure of whether a feature is scale-persistent.

### C. One-twelfth-octave curve only

Pros:
- preserves localization and lower-frequency detail well.

Cons:
- exposes too much narrow structure to a solver whose purpose is broad normalization;
- increases risk of treating comb teeth as broad imbalance.

### D. Frequency-varying / psychoacoustic / ERB smoothing

Pros:
- useful for perceptual display or equalization workflows;
- can follow known changes in auditory frequency resolution.

Cons:
- Module 1 belongs to the physical Stage-1 normalization path, not the auditory PPM stage;
- changing smoothing scale with frequency makes correction authority frequency-policy-dependent before the auditory model is involved;
- common ERB/psychoacoustic smoothers are especially broad at low frequencies and can obscure low-frequency physical structure;
- REW-style variable smoothing is intentionally very fine below 100 Hz and may preserve modal/comb detail that this broad representation is meant to suppress.

### E. Multi-scale representation without blending

Compute both:

- `broad_db = S_1/6[M]`
- `detail_db = S_1/12[M]`

and retain the scale residual

- `scale_residual_db = detail_db - broad_db`

Pros:
- the line solver can operate only on an unambiguous broad curve;
- the finer curve is preserved as evidence rather than mixed into the broad target;
- large disagreement between scales flags narrow/local structure;
- agreement between scales provides evidence that a hill or shelf persists across bandwidths;
- cleanly separates Module 1 representation from Module 3 authority.

Cons:
- requires two representations rather than one;
- acceptance thresholds for scale persistence must be established later rather than hidden inside a blend coefficient.

## Provisional decision

Use the multi-scale, non-blended architecture (Alternative E) as the Module 1 implementation candidate:

1. Compute the native unsmoothed log-frequency magnitude representation from each L/R impulse response.
2. Compute a one-sixth-octave-like Gaussian broad curve.
3. Compute a one-twelfth-octave-like Gaussian detail curve.
4. Expose the one-sixth curve as the only `broad_db` surface intended for Module 2 acoustic-line solving.
5. Preserve the one-twelfth curve and `detail_db - broad_db` as secondary evidence for later Module 3 event/null authority.
6. Do not use the prior 70/30 blend as the solver input unless acceptance testing shows that the single-scale broad curve loses a required physical feature.

This decision remains provisional until synthetic acceptance tests compare the alternatives.

## Required acceptance tests before finalizing

### 1. Flat identity

A perfectly flat input remains flat under both smoothing scales within numerical tolerance.

### 2. Constant gain invariance

Adding a constant dB gain before smoothing produces the same constant dB gain after smoothing and does not create frequency-dependent structure.

### 3. Known 170 Hz broad error

Create a synthetic broad positive error centered at 170 Hz with controlled bandwidth and amplitude. The one-sixth broad curve must preserve its center and enough of its amplitude/area that Module 2 can identify it as a broad excess.

Compare one-sixth, one-twelfth, the legacy 70/30 blend, and any candidate robust smoother on the same fixture.

### 4. Narrow comb rejection

Add alternating narrow peaks/notches or a narrow interference notch to an otherwise smooth response. The one-sixth broad curve must attenuate those features substantially relative to the unsmoothed and one-twelfth curves.

### 5. Broad shelf preservation

A low-frequency shelf or broad tilt must remain recognizably a shelf/tilt rather than being converted into a localized event.

### 6. Edge behavior

20 Hz and 20 kHz boundaries must not be biased by zero-padding or truncated-kernel energy. Kernel normalization must be local at the boundaries.

### 7. Sampling-density invariance

Equivalent responses sampled at different FFT/bin densities must produce materially equivalent broad/detail curves after interpolation onto the canonical log-frequency analysis grid.

## Implementation constraints

- Work on magnitude in dB for the broad-line representation unless a test demonstrates a reason to smooth linear power/amplitude instead.
- Define a canonical logarithmic analysis grid explicitly; do not let raw FFT bin density determine smoothing behavior.
- Do not modify the original Module 0 measurement object.
- Do not perform phase correction, time-window modification, or minimum-phase conversion here.
- Do not average L and R together.
- Do not use LR as a substitute for either channel.
- Preserve provenance linking every derived response back to its source measurement.

## Open implementation question

The first coding task is not the line solver. It is a small comparison harness that implements the candidate log-frequency kernels and runs the acceptance fixtures above. The Module 1 final decision should be based on those results, especially the tradeoff between 170 Hz broad-error retention and narrow-comb rejection.
