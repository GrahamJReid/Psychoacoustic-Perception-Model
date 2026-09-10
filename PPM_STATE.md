# PPM State

Last architectural checkpoint: 2026-09-10

This file is the first document to read when resuming PPM development. Repository code/spec/tests outrank chat recollection when they disagree.

## Current hypothesis

PPM estimates the frequency-resolved difference between the perceptual result of the measured reproduction system and an ideal reference at the same intended listening condition.

`PPM(f) = P[h_measured, level] - P[h_ideal, level]`

`PPM(f)=0` is the target.

## Current architecture

### Stage 1 - acoustic normalization

- One acoustic reference spans 20 Hz-20 kHz.
- It is a physical zero, not a house curve or equal-loudness contour.
- Broad, stable, spatially supported excesses receive strong cut authority.
- Project engineering rule: trustworthy broad excess should be driven to no more than approximately +1 dB above the acoustic reference.
- Deficits/nulls do not automatically receive inverse gain.
- Low-frequency extension is retained; excess bass is attenuated toward the same reference rather than removed with a high-pass filter.
- L/R filters are derived independently. LR is a stereo/coherence constraint, not a replacement for separate source measurements.

### Stage 2 - PPM refinement

- Remeasure the Stage-1 corrected system.
- Evaluate full IR behavior against an ideal reference using the auditory model.
- PPM may justify departures from the acoustic line when modeled perceptual evidence supports them.
- A PPM residual is an error signal, not automatically an EQ curve; candidate correction must be rerendered and PPM recomputed.
- Boost authority remains constrained by physical correctability.

## Phase policy

- Preserve the existing objective RAW5-derived phase architecture as the current reference.
- Correct only stable, physically attributable single-speaker excess phase.
- Do not use arbitrary phase-correction percentages.
- Do not blindly invert room-dominated low-frequency phase.
- Phase observability is not phase-correction authority.

## Current listening reference

**Beta 3** is the current listening/regression reference.

It combines:
- existing objective phase work;
- inherited modest PPM-derived shaping from Beta 1;
- full-band acoustic-line normalization.

Important: Beta 3 has not yet received a fresh PPM pass after its full-band normalization.

Reported validation observations include reduced thickness, improved balance, bass belonging more clearly to the image, spaciousness less conflated with bass weight, and more proportional piano reproduction. These are validation observations, not target-curve coefficients.

## Immediate next experimental step

1. Preserve Beta 3 unchanged.
2. Acquire fresh Beta 3 L/R center repeats and spatial/stereo evidence.
3. Implement/verify the PPM engine against acceptance tests before trusting a fresh residual.
4. Run fresh measured Beta 3 IRs through PPM.
5. Generate a next Beta only from physically admissible residuals.
6. Remeasure and verify movement toward PPM=0.

## Non-negotiable process rule

Do not implement or modify PPM from conversational memory alone. Read `PPM_STATE.md`, `PPM_SPEC.yaml`, relevant docs, current source, and tests first.
