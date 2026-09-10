# Psychoacoustic Perception Model (PPM)

PPM is a research system for converting raw loudspeaker-room impulse-response measurements into physics-constrained FIR correction filters.

The governing architecture is:

`RAW IR -> ACOUSTIC ZERO -> CORRECTION AUTHORITY -> FIR -> REMEASURE -> PPM -> FIR RESIDUAL -> VERIFY`

The project separates two tasks that should not be conflated:

1. **Acoustic normalization** establishes a coherent 20 Hz-20 kHz physical reference and removes broad, stable, correctable excess energy while treating deficits/nulls conservatively.
2. **PPM refinement** compares the corrected measured system against an ideal reference through an auditory model and estimates the remaining frequency-resolved perceptual residual.

The final objective is:

`PPM(f) = 0 dB  <=>  modeled perceptual neutrality`

The acoustic line is a physical prior/constraint. PPM is the perceptual residual. Neither replaces the other.

## Development rule

**Zero stays sacred.** If a candidate near PPM=0 sounds systematically wrong against a physically normalized reference, investigate the model, calibration, measurement state, temporal reduction, or correction authority rather than redefining zero as a preference curve.

## Repository map

- `PPM_STATE.md` - current authoritative project state and next step
- `PPM_SPEC.yaml` - machine-readable design invariants
- `docs/ARCHITECTURE.md` - system architecture and decision boundaries
- `docs/RESEARCH.md` - research index and literature links
- `src/ppm/` - implementation modules
- `tests/` - acceptance and regression tests
- `fixtures/` - frozen measurement/probe/reference fixtures

## Status

Research project. Not an ISO-certified room-correction product. Published psychoacoustic work is used where justified; project-specific engineering rules are labeled as such.
