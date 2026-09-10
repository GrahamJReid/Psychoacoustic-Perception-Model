# Module 0 Decision Record — Measurement Representation and I/O

Date: 2026-09-10
Status: accepted for first implementation

## Scope

Version 1 supports **REW text impulse-response exports only**. Other formats are intentionally excluded for now to keep parsing and provenance unambiguous.

## Canonical rules

- Preserve the raw impulse exactly as imported.
- Preserve the native sample rate; resampling is an explicit downstream operation, never an import side effect.
- Preserve original acoustic timing / propagation information. Any analysis alignment must create a derived representation rather than rewrite the source.
- Raw imported measurements are immutable.
- REW is trusted to apply microphone calibration. PPM does not ingest the mic calibration file directly in Module 0.
- Version 1 is a single-microphone system.
- New FIR correction is always derived independently from **L** and **R** source measurements. There is no common L/R correction stage.
- **LR** measurements are diagnostic stereo/coherence evidence and cannot be the sole source for deriving independent L/R FIRs.

## Measurement identity

Human-facing labels are listening-position based, for example:

- `LP L #1`
- `LP R #2`
- `LP LR #3`
- `LP 3 in right L #1`
- `LP 3 in right R #1`

Internally, position is structured numerically as x/y/z offset from LP so filenames never become the source of truth.

Coordinate convention for the first implementation:

- +x = listener-right
- -x = listener-left
- +y = forward
- -y = back
- +z = up
- -z = down

Exact canonical spatial-cloud geometry is deliberately deferred to the correction-authority/spatial-sampling review. Module 0 can represent arbitrary offsets.

## Repeat protocol

Current research protocol requires **three repeats per measurement condition**.

The purpose is not merely averaging. Three repeated sweeps provide within-position repeatability evidence that can later be separated from true between-position spatial variation.

At the main listening position, the intended research-grade set is:

- 3 × LP L
- 3 × LP R
- 3 × LP LR

At each selected spatial offset:

- 3 × L
- 3 × R

LR offset measurements are optional diagnostic additions when stereo/coherence behavior needs investigation.

## Measurement session

Each measurement belongs to a lightweight session identifier representing an unchanged acquisition/playback state. The session records facts REW cannot reliably infer, currently:

- session identifier;
- active filter/state;
- pink-noise reference level at LP in dBA Slow;
- generator reference level in dBFS;
- optional notes.

This prevents measurements from different playback/filter states or calibration frames from being treated as directly comparable merely because their plotted dB coordinates look similar.

## Level policy

Stage-1 acoustic normalization fundamentally uses **relative response shape** and does not require absolute SPL calibration of every IR sample.

PPM itself is level dependent, so a measurement session must carry an acoustic operating-level anchor.

Current research protocol:

1. Set the intended REW generator/sweep level (historically −12 dBFS for the raw campaign).
2. Play REW pink noise through the same playback path and output-gain state.
3. Read the level at LP with REW's SPL meter.
4. Record the actual `reference_noise_dba_slow` value in the session.
5. Do not assume that −12 dBFS pink noise and a −12 dBFS sweep have identical acoustic RMS/crest-factor behavior; the dBFS setting and measured acoustic level are separate metadata.

Current **PPM engineering operating window** for research sessions: approximately **65–80 dBA Slow at LP**, with approximately **70 dBA Slow** as the nominal development condition.

This range is a project operating rule, not a Moore/Glasberg or ISO constant. It may be revised after dedicated level-dependence validation. Out-of-range sessions should be flagged before use in absolute PPM processing rather than silently normalized into range.

## Provenance

Every imported measurement stores:

- original filename;
- SHA-256 hash of the source file;
- REW header lines/metadata;
- native sample interval/rate;
- source (L/R/LR);
- role (LP or offset);
- repeat index;
- spatial offset;
- session metadata.

Derived objects must retain lineage back to immutable source measurements in later modules.

## Implementation boundary

Module 0 does **not** perform:

- resampling;
- peak alignment;
- time windowing;
- normalization;
- smoothing;
- minimum-phase conversion;
- acoustic-line solving;
- PPM calculations;
- FIR generation.

Its job is to make later mistakes harder by preserving exact data, identity, timing, level context, and provenance.
