# PPM next — SIGMA 4.8F research roadmap (2026-11-24)

Status: proposed research branch, not validated coefficients or a release. This index supplements PPM_STATE.md and PPM_SPEC.yaml; it does not overwrite historical checkpoints. The November listening control is SIGMA 4.8F (user preference), while BETA12.16 remains the historical September regression reference and DELTA45 the October macro-voicing comparator. See ../LR_PHYSICAL_LINE_MAGNITUDE_OBJECTIVE.md for the superseding LR-first objective.

## Research evidence and decisions

[R1] Glasberg & Moore (2002), JAES 50(5), 331–342, https://aes.org/publications/elibrary/elibrary-page/?id=11081 — waveform-based excitation, specific loudness and attack/release integration. Corrects the article ID in the older research index. Use as an auditory baseline, not an EQ prescription.
[R2] ISO 532-3:2023, https://www.iso.org/standard/69856.html — standardized stationary/time-varying loudness under specified listening conditions. Public abstract inspected; full normative text not obtained. Do not claim compliance.
[R3] AMT 1.2.0 glasberg2002, https://amtoolbox.org/amt-1.2.0/doc/models/glasberg2002.php — monaural reference implementation, 32 kHz internal sample rate. Inspect source, license, calibration convention and intermediate outputs before integration; resampling implies restricted model bandwidth, not permission to correct above it.
[R4] Cecchi, Carini & Spors (2018), Room Response Equalization—A Review, https://doi.org/10.3390/app8010016 — direct/early/late distinction, spatial robustness, nonuniform resolution, inversion and pre-echo risks. Supports constraints, not specific PPM weights.

Existing docs/RESEARCH.md holds additional candidate references (Fazenda modal decay, Lee/Cabrera reverberance, binaural inhibition). Reverify primary papers and applicable experimental scope before deriving coefficients. Never convert RT directly to EQ dB.

## Implementation contract (proposal)

1. Ingest calibrated raw and F-processed L/R/LR REW IRs, timing origin, sample rate, sweep settings, microphone calibration, absolute pressure scaling, position and FIR hash; retain original files. Verify repeats and measured coherent LR against predicted complex sum. Do not normalize channels independently for stereo comparison.
2. Define two references: delayed unit transfer at common calibrated gain (diagnostic ideal), and a physically realizable direct/early target with natural LF boundary (optimization prior). Report sensitivity to reference choice; neither is proven perceptual neutrality.
3. Render identical deterministic probes through reference and measured IR: pink noise, band bursts, harmonic complexes, transients and licensed/user-owned music. Include correlated mono, independent stereo and single-channel cases; use common gain and documented SPL e.g. 65/75/85 dB as proposed test levels, not measured listening levels. Preserve padding and tails. No ear-level or binaural claim from single microphone.
4. Implement ERB excitation diagnostic in Python, then adapter to pinned AMT model or verified ISO implementation. Retain time-by-band specific loudness if exposed; inspect source if not. Keep excitation dB distinct from loudness sones. Record dependency version, license, model assumptions, valid bandwidth, numerical tolerances and calibration. No invented perceptual coefficients.
5. Retain signed spectral residual, onset, sustained and post-offset loudness residuals separately. For each band/time cell use measured minus ideal specific loudness (sones/ERB); report normalized error only with documented denominator and silence floor. Summarize by probe, level and position; don't collapse into a single score until weighting sensitivity evaluated.
6. Candidate optimizer: independent L/R bounded smooth incremental attenuation atop F, initial phase unchanged apart from common latency; evaluate complex LR physical objective separately from auditory loss. Use Pareto comparisons across onset, sustain, tail, spatial worst case and headroom. Reject changes that trade intact attack for quieter tail, introduce pre-response, or worsen held-out positions. No boost initially; no null filling. Phase changes separate branch requiring robust evidence.
7. Render candidate, recompute on full convolution, validate electrical integrity across sample rates, measure again, compare level-matched blind/randomized listening with F. If persistent tail cannot be improved without direct-sound damage, classify as treatment/placement candidate rather than forcing EQ.

## Work queue and acceptance gates

- [ ] A: fixture manifest with checksums, calibration and reproducible measurement ingestion; use current src/ppm/measurement_io.py and existing tests.
- [ ] B: deterministic excitation diagnostic with tests: identity, known gain/band error, rate invariance within common bandwidth, pure delay after alignment, long tail at matched spectral level. Label as excitation only.
- [ ] C: select and pin auditory engine; benchmark against reference implementation for tones, durations, AM noise, level changes and silence. Document tolerance before evaluation.
- [ ] D: waveform comparator with paired level calibration, time/band residuals, synthetic reflection and masking probes; verify sign, units, padding and timing.
- [ ] E: acquire F center repeats and offsets (left/right/forward/up), matched raw bypass data, LR repeats; hold out positions. Compare 500–800 Hz and bass without preselecting correction.
- [ ] F: optimize candidate and run all physical, temporal, spatial, electrical and listening gates. Package only after validation.

Proposed future layout: src/ppm/{excitation,loudness,probes,comparison,optimizer}.py; tests/test_<module>.py; docs/ppm-next/experiments/<date>-<id>.md; fixtures/manifests/; keep large local audio/FIR data out of Git unless explicitly approved. Each experiment records commit, hashes, parameters, source citations, outputs and decision. Do not promote undocumented chat results into regression data.

## SIGMA experiment status

Earlier chat reported excitation excess near 200/630/800 Hz and asymmetric 500 Hz late energy. These values lack a reproducible run manifest in this repository and are unverified here; rerun from original measurements before use. Zero-phase band weighting can smear time-domain energy; use causal analysis or explicitly characterize analysis-filter delay and leakage. Separate room behavior from FIR behavior using raw/processed measurements and electrical FIR auditing. No new computed PPM result, source code, or FIR is claimed by this checkpoint.
