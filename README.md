# Psychoacoustic Perception Model (PPM)

PPM is a research system for converting raw loudspeaker-room impulse-response measurements into physics-constrained FIR correction filters.

The current governing architecture is:

`TRUE RAW IR -> PHYSICAL LINE -> CORRECTION AUTHORITY -> PPM -> BOUNDED PHASE CORRECTION -> LF EXTENSION CEILING -> FIR -> REMEASURE -> VERIFY`

The project separates tasks that should not be conflated:

1. **Acoustic normalization** establishes a coherent 20 Hz-20 kHz physical reference and removes broad, stable, correctable excess energy while treating deficits/nulls conservatively.
2. **PPM refinement** compares the corrected measured system against an ideal reference through an auditory model and estimates the remaining frequency-resolved perceptual residual.
3. **Phase correction** receives bounded authority only when supported by robust physical/spatial evidence; stereo LR level recovery is not itself the objective.
4. **Low-frequency extension policy** preserves naturally available room-supported output while refusing to manufacture deep extension merely to reach the line.

The final objective remains:

`PPM(f) = 0 dB  <=>  modeled perceptual neutrality`

The acoustic line is a physical prior/constraint. PPM is the perceptual residual. Neither replaces the other.

## Current reference

**BETA12.16_RAW_LF_CEILING_20_60** is the current best ATC-only listening/regression reference.

Its complete system specification, stage order, do/don't rules, phase architecture, ATC-informed LF philosophy, measured LF audit, validation gates, and external resources are documented in:

- `docs/BETA12_16_REFERENCE_SYSTEM.md`

`BETA12.15_DIRAC_TRINNOV_PHASE_RECONSTRUCTION` remains the phase/control parent.

## Development rule

**Zero stays sacred.** If a candidate near PPM=0 sounds systematically wrong against a physically normalized reference, investigate the model, calibration, measurement state, temporal reduction, phase authority, loudspeaker-bandwidth constraint, or correction authority rather than redefining zero as a preference curve.

## Repository map

- `PPM_STATE.md` - current authoritative project state and next step
- `PPM_SPEC.yaml` - machine-readable design invariants
- `docs/BETA12_16_REFERENCE_SYSTEM.md` - definitive current reference-filter methodology
- `docs/ARCHITECTURE.md` - compact system architecture and decision boundaries
- `docs/RESEARCH.md` - research index and literature/manufacturer links
- `docs/BETA12_PPM_FINDINGS.md` - historical measured-feedback Beta 12 findings
- `src/ppm/` - implementation modules
- `tests/` - acceptance and regression tests
- `fixtures/` - frozen measurement/probe/reference fixtures

## Status

Research project. Not an ISO-certified room-correction product. Published psychoacoustic, room-EQ, manufacturer, and commercial-correction documentation is used where justified; project-specific engineering rules and reconstructed commercial-style behaviors are labeled as such.
