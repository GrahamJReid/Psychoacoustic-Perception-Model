# Broadband Calibration-Cut Experiment

Status: required validation experiment before trusting the closed-loop PPM optimizer

## Purpose

Before asking PPM to solve a complex room-correction residual, apply a **known broadband attenuation to every frequency** and measure what the complete system does in response.

This gives PPM a deliberately simple perturbation with a mathematically known input. It is a first-pass closed-loop validation dataset for:

- measurement repeatability;
- file/calibration-frame handling;
- room/system linearity;
- level dependence in the perceptual model;
- preservation of phase and timing;
- correct sign/magnitude of the PPM residual;
- detection of hidden normalization bugs.

## Core experiment

Start from one frozen playback state `F(f)`.

Create a calibration condition containing only a frequency-independent gain `g < 1`:

`F_cut(f) = g F(f)`

For a calibration cut of `C` dB:

`g = 10^(C/20)`

where `C` is negative.

Example for a -3 dB test:

`g = 10^(-3/20) ~= 0.70795`

The power ratio is approximately 0.501.

No frequency-dependent shaping and no deliberate phase correction are allowed in the calibration-cut filter.

## Recommended first condition

Use **-3.0 dB broadband** as the canonical first test.

Reasoning:

- large enough to resolve robustly against measurement variation;
- small enough that a nominal ~70 dBA operating condition remains near the current PPM research window;
- mathematically simple;
- does not materially change system headroom or loudspeaker operating regime.

This -3 dB value is a PPM engineering test choice, not a psychoacoustic constant.

## Measurement protocol

Do not move the microphone or alter any physical system setting between reference and cut conditions.

At the listening position acquire:

Reference state:
- 3 x LP L
- 3 x LP R
- 3 x LP LR

Calibration-cut state:
- 3 x LP L
- 3 x LP R
- 3 x LP LR

The cut condition must differ only by the known broadband gain.

Spatial-offset repetitions can be added after the LP test passes; they are not required for the first linearity/calibration validation.

Record both playback states as separate measurement sessions with explicit linkage:

- `reference_session_id`
- `calibration_session_id`
- `calibration_gain_db = -3.0`
- active parent filter hash/version
- REW sweep level
- LP reference-noise dBA Slow

## Acoustic expectation

For an approximately linear loudspeaker-room system, multiplying the electrical input by a constant gain should multiply the measured pressure response by the same gain.

Therefore, away from the noise floor / distortion limits:

`20 log10(|H_cut(f)| / |H_ref(f)|) ~= -3 dB`

across frequency.

The **shape** of the transfer function should remain essentially unchanged after compensating for the known gain.

The room's modal frequencies, reflection delays, and linear decay constants should not move merely because the system is played 3 dB lower. Apparent decay estimates can change when measurement dynamic range/noise-floor interaction changes, while perceptual decay/reverberance can change because the auditory model is level dependent. These phenomena must not be confused.

## Phase expectation

A real positive scalar gain has zero phase:

`angle(g) = 0`

Therefore the reference and cut conditions should have essentially the same phase/group-delay structure after accounting for normal measurement variability.

A large frequency-dependent phase difference indicates a measurement, processing, system-nonlinearity, or alignment problem and should fail the experiment.

## PPM expectation

This experiment has two distinct uses.

### A. Calibration / implementation invariance

If the PPM analysis is intentionally comparing **shape independent of operating level**, compensating the known -3 dB calibration gain should recover the same underlying acoustic shape and should not create a false frequency-dependent residual.

### B. Real level dependence

If the measured and ideal signals are both evaluated at their actual acoustic operating levels, PPM is allowed to change because loudness/specific-loudness processing is nonlinear with level.

However, the change must arise from the implemented auditory model, not from accidental file normalization or a hidden frequency tilt.

The experiment therefore helps separate:

`known broadband level change`

from

`frequency-dependent room/correction change`.

## Closed-loop sanity requirements

The first closed-loop system should pass all of the following before complex optimization is trusted:

1. The importer preserves both sessions and their level metadata distinctly.
2. Measured broadband delta is close to the commanded calibration cut over the trustworthy frequency region.
3. Residual after subtracting the known cut is approximately flat rather than frequency shaped.
4. Phase/group-delay structure remains stable within repeatability limits.
5. The PPM engine responds with the correct sign to the lower-level condition.
6. Any frequency dependence in PPM is explainable by the auditory model and reproducible in synthetic identity-room tests.
7. Applying the inverse known gain in a synthetic closed loop returns the system to the reference condition within numerical tolerance.

## Why this matters

This experiment gives the project a ground-truth intervention. We know exactly what was changed before measuring the room again. If PPM cannot correctly explain and reverse a uniform broadband perturbation, it should not yet be trusted to interpret a complicated mixture of modal energy, masking, temporal persistence, spatial cancellation, and frequency-dependent FIR correction.
