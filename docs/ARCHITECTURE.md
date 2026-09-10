# PPM Architecture

## 1. Design premise

A room measurement mixes direct response, boundary reinforcement, modes, destructive interference, reflections, decay, source interaction, and spatial variation. A single SPL trace cannot by itself determine correction authority.

PPM therefore separates physical acoustic normalization from perceptual residual modeling.

## 2. Stage 1: full-band acoustic zero

Define one acoustic reference `A_ref(f)` spanning 20 Hz-20 kHz.

For each source channel, derive robust broad-response evidence from repeated center measurements and nearby spatial offsets. A feature earns strong attenuation authority when it is broad, repeatable, spatially supported, and physically correctable.

Conceptual broad response:

`S(f) = robust_smooth(20 log10 |H(f)|)`

Current recovered broad representation:

`S ~= 0.70 * S_1/6oct + 0.30 * S_1/12oct`

A conservative excess consensus can be constructed from center and spatial evidence:

`S_consensus(f) = min(S_center(f), S_spatial(f))`

Current project excess rule:

`Delta_A(f) = min(0, A_ref(f) + 1 dB - S_consensus(f))`

This is intentionally asymmetric. It is strong against trustworthy excess and conservative against deficits.

### The line exists even where the speaker cannot reach it

A 20 Hz-20 kHz reference does not imply mandatory boost to 20 Hz or 20 kHz. The line defines acoustic zero. Correction authority determines whether a deviation is safely actionable.

### Low-frequency extension

Do not use a high-pass filter merely to make bass look proportional. Preserve extension and attenuate broad excess toward the common reference. If the system naturally falls below the reference at the lowest frequencies, that deficit does not drag the entire line downward and does not automatically earn boost.

## 3. Null logic

A pressure minimum at one microphone point is not automatically missing acoustic energy. Destructive interference can produce a deep notch while the underlying components remain energetic.

Default null questions:

1. Does the deficit repeat across center sweeps?
2. Does it remain at nearby spatial offsets?
3. Is it present in the individual source channel, or mainly in LR summation?
4. How broad is it?
5. How much boost would be required?
6. Is the loudspeaker/headroom capable of supplying that boost?
7. Does phase/coherence evidence indicate cancellation?
8. Does PPM actually report a perceptual deficit after normalization?

Deep narrow spatially unstable nulls and LR-only cancellations default to no boost. Broad stable deficits may become limited-boost candidates only after passing physical-correctability checks.

## 4. Phase architecture

Phase is not optimized for visual flatness. Correction authority requires stable, physically attributable single-speaker excess phase. Room-dominated low-frequency phase is observed but not blindly inverted.

Current reference phase work is RAW5-derived. Magnitude-only Beta stages should preserve that architecture using real-positive transfer multipliers, with finite-FIR phase deviation audited.

## 5. Stage 2: PPM

PPM compares the perceptual consequence of the measured corrected impulse response with an ideal reference under the same intended listening condition.

`PPM(f) = P[h_measured, level] - P[h_ideal, level]`

The auditory path is conceptually:

`IR -> probe convolution -> auditory filtering/excitation -> specific loudness -> temporal integration -> frequency-resolved residual`

The IR is primary. Decay, reflection structure, phase, and magnitude influence the convolved signal upstream; they are not assigned arbitrary post-hoc dB penalties.

## 6. PPM residual is not automatically -EQ

Auditory filters overlap and corrections can alter masking, temporal behavior, and adjacent-band excitation. Therefore:

`candidate -> rerender IR -> recompute PPM -> verify improvement`

Only physically admissible corrections that demonstrably move PPM toward zero without new artifacts should be accepted.

## 7. Event catalog

Every correction-relevant event should eventually have:

- measured identification rule;
- psychoacoustic mechanism;
- trustworthy evidence;
- allowed actuator;
- invalidation condition.

Initial event classes:

- broad stable magnitude excess;
- broad stable magnitude deficit;
- narrow LR cancellation;
- modal persistence;
- fast-decay feature;
- stable speaker excess group delay;
- spatial phase variation;
- LR phase/coherence interaction;
- reflection/comb structure;
- program-dependent PPM discrepancy.

## 8. Closed loop

`raw measurement -> acoustic normalization -> FIR -> actual remeasurement -> PPM -> admissible residual -> FIR -> remeasurement`

A large Stage-1 change invalidates stale PPM residuals. Fresh measurements are required before claiming a fresh PPM-neutral state.
