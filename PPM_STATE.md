# PPM State

Last architectural checkpoint: 2026-09-13

This file is the first document to read when resuming PPM development. Repository code/spec/tests outrank chat recollection when they disagree.

## Current hypothesis

PPM estimates the frequency-resolved difference between the perceptual result of the measured reproduction system and an ideal reference at the same intended listening condition.

`PPM(f) = P[h_measured, level] - P[h_ideal, level]`

`PPM(f)=0` is the target.

## Current architecture

The current end-to-end reference architecture is:

`TRUE RAW IR -> PHYSICAL LINE -> PHYSICAL CORRECTION AUTHORITY -> PPM -> BOUNDED PHASE CORRECTION -> ATC-INFORMED LF EXTENSION CEILING -> FIR -> REMEASURE -> VERIFY`

The definitive current human-readable system document is:

- `docs/BETA12_16_REFERENCE_SYSTEM.md`

### Stage 1 - physical acoustic normalization

- One horizontal acoustic reference spans 20 Hz-20 kHz.
- It is a physical zero, not a house curve or equal-loudness contour.
- The line height is derived from a robust central-band plateau and extended through the full band; do not anchor it to a local null/cancellation region.
- Broad, stable, spatially supported excesses receive strong cut authority.
- Project engineering rule: trustworthy broad excess should be driven to no more than approximately +1 dB above the acoustic reference unless a later evidence-based revision supersedes that tolerance.
- Deficits/nulls do not automatically receive inverse gain.
- L/R filters are derived independently. LR is a stereo/coherence constraint, not a replacement for separate source measurements.

### Low-frequency extension rule - current ATC-only branch

Below the loudspeaker's reliable LF region, the physical line becomes a **ceiling, not a mandatory target**.

- If natural raw output exceeds the physical line, cut toward the line.
- If natural raw output is on the line, preserve it.
- If natural raw output falls below the line, do not force it upward merely to make the graph flat.
- Preserve room-supported extension; do not impose the SCM20 anechoic rolloff as an in-room target.
- Do not manufacture deep extension with electrical boost below the speaker's comfort zone.
- Do not high-pass merely for visual proportionality.

BETA12.16 implements this from true Aug. 7, 2026 raw 3-inch L/R center + spatial measurements, with LR center repeats as stereo validation. Its raw audit shows real room-supported excess around roughly 40-52 Hz, especially in R, while 20-35 Hz is natural rolloff and 55-60 Hz is deficit/cancellation-like.

### Stage 2 - PPM refinement

- Remeasure the physically normalized system.
- Evaluate full IR behavior against an ideal reference using the auditory model.
- PPM may justify departures from the acoustic line when modeled perceptual evidence supports them.
- A PPM residual is an error signal, not automatically an EQ curve; candidate correction must be rerendered and PPM recomputed.
- Boost authority remains constrained by physical correctability and loudspeaker capability.
- Listening impressions are validation flags only; they do not define the target.

## Current phase policy

BETA12.16 inherits BETA12.15 phase unchanged to numerical precision.

Current phase architecture:

1. bounded independent L/R direct/excess-phase correction where source-attributable behavior is observable;
2. bounded multi-position interspeaker differential-phase correction informed by actual measured Dirac ATC-only behavior and public Dirac/Trinnov architecture;
3. no LR-SPL-maximization objective;
4. no arbitrary correction percentages;
5. no copying a phase correction from one channel to the other;
6. no blanket rule that LF phase is forbidden — low-frequency authority instead requires stronger evidence because direct/room separation is difficult;
7. no blind inversion of room-dominated LF phase;
8. constrain pre-response/pre-ringing and unintended common timing changes.

Important historical finding: BETA12.13 improved separation/sharpness when the earlier added LF differential phase was removed at constant magnitude. Therefore better LR summation alone is not sufficient phase authority.

## Current listening / regression reference

**BETA12.16_RAW_LF_CEILING_20_60** is the current best overall ATC-only listening/reference filter.

It combines:

- the established physical-line philosophy;
- PPM-derived spectral work inherited through the Beta 12 lineage;
- the BETA12.15 bounded phase architecture;
- a corrected true-raw LF extension policy that harvests natural room-supported output down to the lowest useful frequencies without manufacturing extension.

Current listening validation after the LF rebuild: the filter opened up and sounded less artificially clamped while retaining the phase/separation character of BETA12.15. It was then judged the best filter produced so far. These observations validate the experiment but are not target coefficients.

Reference hierarchy:

- BETA12.16 = current best overall ATC-only benchmark.
- BETA12.15 = phase/control parent.
- Future candidates must beat BETA12.16 rather than replacing it by default.

## Current artifact identity

- `BETA12.16_RAW_LF_CEILING_20_60_CAMILLA.zip`
  - SHA-256: `6c086c9c6fa142fd25652694b4633721aeb751840e5585b0151e6a65fed9e6dc`
- `BETA12.16_RAW_LF_CEILING_20_60_ROON.zip`
  - SHA-256: `32e5de399b90bd13d2ed8a336070904252bd508342cfbdaac3cdd61360a1079b`

## Immediate next experimental policy

1. Preserve BETA12.16 unchanged as the ATC-only control.
2. Do not change its phase casually; phase experiments must branch.
3. If a fresh PPM finishing pass is attempted, acquire fresh BETA12.16 L/R/LR measurements first.
4. Any 2.2 music/subwoofer work is a separate branch with a new physical substrate; do not silently overwrite the ATC-only reference.
5. For the planned 2.2 branch, ATC's SCS70 Pro documentation supports 65 Hz as an initial SCM20ASL Pro subwoofer setting, but it is a starting point rather than an immutable crossover law.
6. Any successor must pass magnitude/phase integrity, spatial robustness, LR stereo constraint, headroom, closed-loop measurement, and listening validation gates.

## Non-negotiable process rules

- Do not implement or modify PPM from conversational memory alone.
- Read `PPM_STATE.md`, `PPM_SPEC.yaml`, `docs/BETA12_16_REFERENCE_SYSTEM.md`, relevant docs, current source, and tests first.
- New FIRs require separate L/R source measurements unless an LR-only/common-mode diagnostic is explicitly declared.
- Never apply a shared frequency-dependent L/R correction merely because LR shows a feature.
- Preserve version labels at the beginning of generated filenames.
- The measured result is ground truth; predicted inverse curves are not sufficient acceptance evidence.
