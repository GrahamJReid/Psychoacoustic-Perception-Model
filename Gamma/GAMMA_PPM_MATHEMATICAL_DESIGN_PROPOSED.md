# Gamma PPM Mathematical Design — Proposed Freeze v0.1

Status: proposed design freeze for synthetic validation; not yet authorized for room correction
Date: 2026-09-20

## 1. Purpose

Gamma PPM is a forward perceptual objective applied only after Gamma physical magnitude has been closed and remeasured.

It does NOT define a house curve and does NOT convert a PPM residual directly into inverse EQ.

Pipeline:

measured IR + calibrated probe -> acoustic pressure waveform -> auditory front end -> specific-loudness field N'(Cam,t)

The same probe and calibration are passed through an ideal comparator. Candidate independent L/R magnitude corrections are optimized to reduce the measured-vs-ideal perceptual loss subject to physical correction authority. Any accepted candidate must then be deployed, remeasured, and recomputed.

## 2. Auditory front end

Primary reference: ISO 532-3:2023 / Moore-Glasberg-Schlittenlacher time-varying loudness architecture, cross-checked against Moore et al. 2016/2018, the Cambridge reference programs, MalcolmSlaney/LoudnessModel, and AMT moore2016.

Gamma uses:
- single-microphone pressure input at the listening-position/head-center location;
- free-field/frontal outer/middle-ear transfer as the primary condition;
- 32 kHz internal auditory-model rate (96 kHz acoustic/probe rendering may be resampled only at the model boundary);
- 1 ms auditory-model time step;
- 0.25-Cam auditory-frequency spacing;
- excitation -> compressive specific loudness -> 2018 temporal smoothing constants;
- retain short-term frequency-resolved specific loudness before summation across frequency.

Do not apply binaural inhibition to UMIK L/R/LR measurements as if they were ear signals. True binaural PPM requires ear/HATS measurements.

Diffuse-field processing is a preregistered sensitivity analysis, not a tunable option.

## 3. Absolute SPL calibration

PPM must operate on pressure, not arbitrary normalized IR amplitude.

For each Gamma measurement campaign:
1. preserve one common scalar calibration across all L/R/LR repeats and corrected states;
2. play a frozen deterministic broadband calibration probe through the exact reproduction chain at the intended operating gain;
3. measure unweighted acoustic SPL/pressure with the calibrated UMIK/REW chain;
4. convolve that same digital probe with the measured IR;
5. solve one scalar pressure calibration K such that the modeled probe RMS pressure matches the measured acoustic pressure referenced to 20 uPa;
6. apply K unchanged to all IRs in that campaign;
7. verify the controlled -3.0 dB electrical intervention produces approximately -3.0 dB acoustic pressure and preserves compensated shape.

No per-file normalization is allowed.

## 4. Ideal comparator

The ideal comparator is not an anechoic loudspeaker fantasy and not a preference curve.

For Gamma magnitude/PPM, construct h_ideal as:
- the frozen Gamma physical magnitude line over the region where the system has physical authority;
- the explicitly preserved natural LF/HF capability behavior where the physical stage has classified a deficit as unsupported;
- a causal compact reference impulse with the same chosen bulk arrival reference as the measured system;
- no room-created resonant persistence/reflection tail;
- no generalized phase correction objective.

The ideal comparator is frozen before examining PPM results. It is identical for measured and candidate comparisons except for the probe.

This means PPM may detect perceptual consequences of room persistence, but physical authority still determines whether magnitude EQ can safely act on them.

## 5. Deterministic probe bank

Freeze waveforms, seeds, hashes, durations, and calibrated levels.

Core probes:
A. broadband stationary shaped noise for steady spectral balance;
B. multitone/ERB-spaced stationary probe for frequency localization;
C. gated broadband bursts for onset/offset and room persistence;
D. ERB-localized tone/noise bursts across the usable band;
E. LF modal bursts centered at 32, 40, 50, 63, 80, 100, 125, 160, 200, 250 Hz;
F. amplitude-modulated carriers/noise at several modulation rates to exercise the 2018 temporal model;
G. known broadband gain probes (+/-3 dB);
H. ecological music excerpts used only as held-out validation, never to define the target.

Primary design level is the frozen intended listening level. Level-dependence validation repeats selected probes at at least -10 dB and +5 dB relative to that reference when safe in simulation.

## 6. Frequency-time residual

Do not define PPM as a direct dB-EQ curve.

For each Cam index k and time frame n, let M=N'_measured(k,n) and I=N'_ideal(k,n).

Use a bounded symmetric contrast as the primary raw residual:

R(k,n) = (M - I) / (M + I + epsilon_k)

where epsilon_k is a fixed numerical/audibility stabilizer derived before room data from the auditory model's near-threshold response, not fitted to Gamma.

Properties required by tests:
- identity -> exactly zero within numerical tolerance;
- sign is positive for perceptual excess and negative for deficit;
- bounded near silent/near-zero regions;
- measured-only tails remain visible rather than disappearing because ideal energy has ended;
- no arbitrary conversion to EQ dB.

Also retain the raw difference M-I and log-ratio diagnostic where numerically valid. These are diagnostics, not separate optimization targets.

## 7. Audibility weighting and loss

Define A(k,n) from the auditory model itself as a fixed monotonic audibility weight based on max(M,I) relative to the model's near-threshold specific loudness at that Cam.

Primary perceptual data term:

J_percept = weighted_mean[ rho(R(k,n)) * A(k,n) ]

where rho is a smooth robust loss (Huber/pseudo-Huber). The exact transition parameter is selected from synthetic known-error/repeatability tests before room data, not by listening.

Do not collapse time before calculating the residual.

For reporting, additionally retain preregistered event windows:
- active/steady;
- offset/early decay;
- late tail.

These expose whether an apparent spectral error is actually persistence.

## 8. Probe aggregation

Calculate J for every probe independently.

Primary aggregate:
- equal weight per probe CLASS, preventing a long/noisy probe from dominating;
- median across repeated realizations within a class;
- arithmetic mean across the frozen probe classes.

Report the worst-class loss separately as a guardrail.

Music validation is reported separately and cannot lower the synthetic/core objective.

## 9. Candidate correction parameterization

PPM actuator is magnitude-only in Gamma.

c_L(f) and c_R(f) are independent smooth log-frequency magnitude functions. They are NEVER collapsed into one common frequency-dependent correction.

Candidate acoustic prediction:
H_L,c(f)=H_L,meas(f) C_L(f)
H_R,c(f)=H_R,meas(f) C_R(f)

Actual LR prediction uses complex acoustic summation from independently corrected L/R.

Parameterization should initially use smooth ERB/log-frequency control points and then render a realizable FIR magnitude response. No candidate may add generalized phase correction in this stage.

## 10. Physical authority mask

The optimizer is subordinate to the Gamma physical classifier.

At each region/channel, allowed action is one of:
- cut allowed;
- bounded boost allowed;
- hold/no actuation.

Cancellation/null protection is asymmetric:
- a low LR caused by cancellation can forbid boost;
- excessive individual-channel/late perceptual energy may still justify attenuation.

This explicitly preserves the Plan 2.2 finding that LR cancellation does not imply absence of excessive stored/channel energy.

## 11. Optimization objective

Minimize:

J_total(c_L,c_R) =
J_percept
+ lambda_s J_smooth
+ lambda_g J_gain
+ lambda_lr J_stereo_guard
+ lambda_h J_headroom

subject to hard correction-authority masks and hard boost/cut/headroom limits.

Regularizers mean:
- J_smooth: penalize unnecessary curvature/complexity;
- J_gain: prefer the smallest correction that produces the perceptual improvement;
- J_stereo_guard: prevent damage to measured LR summation/coherence outside authorized regions;
- J_headroom: prevent unsafe positive gain/peak demand.

Lambdas and hard limits must be frozen using synthetic validation and physical system limits before real Gamma optimization.

No optimizer output is accepted merely because predicted J decreases.

## 12. Equivalent-dB diagnostic

For human-readable plots only, define local equivalent input gain by numerical calibration:

At a selected Cam/time/probe feature, vary a known broadband or local ideal-path electrical gain g until the auditory-model change matches the observed perceptual residual under the same metric.

Report that g as an equivalent-input-gain diagnostic.

It is NOT the actuator and is NOT automatically negated into EQ.

## 13. Numerical zero and stopping

Two different zeros are required.

Numerical identity zero:
determined from identical-input runs and implementation cross-checks; expected to be near machine/numerical tolerance.

Experimental PPM stopping tolerance:
determined empirically from:
- repeated identical synthetic runs;
- repeated physical L/R/LR Gamma measurements;
- microphone/repositioning repeatability;
- calibration-cut repeatability.

Freeze the tolerance before optimizing the real room. Stop when improvement is smaller than the preregistered repeatability/noise floor or when no admissible candidate produces a statistically/repeatably meaningful reduction.

Do not invent a fixed universal PPM-dB tolerance.

## 14. Mandatory synthetic suite

Before room authority:
1. identity;
2. +/-3 dB broadband gain;
3. known band error at several frequencies;
4. auditory-filter spread/sign test;
5. progressively longer same-magnitude resonant persistence;
6. Fazenda LF modal-decay sanity across 32-250 Hz;
7. level-dependence test;
8. free-field vs diffuse-field sensitivity report;
9. channel independence;
10. LR cancellation with independent-channel excess;
11. unsupported LF rolloff/no-boost test;
12. optimizer recovery of a known admissible correction;
13. optimizer refusal of an inadmissible null boost;
14. rerendered closed-loop reduction;
15. implementation cross-check against independent Moore/ISO-compatible reference outputs.

## 15. Fazenda validation rule

Fazenda et al. is validation evidence, not a fitted target.

Synthetic LF modes should produce increasing temporal/perceptual deviation with increasing decay, and the model should qualitatively reflect the strong frequency dependence observed in published modal audibility thresholds.

Failure does not authorize hand-weighting PPM until the auditory-model/probe/loss mismatch is understood.

## 16. Gamma room acceptance loop

After synthetic freeze:
1. acquire Gamma raw/control measurements;
2. close physical magnitude;
3. remeasure fresh Gamma-magnitude L/R/LR IRs;
4. compute baseline PPM;
5. optimize physically admissible independent L/R magnitude candidate;
6. render Camilla FIR;
7. deploy;
8. remeasure L/R/LR;
9. recompute PPM from measured IRs;
10. accept only measured improvement with magnitude/stereo/headroom integrity;
11. repeat until stopping criterion;
12. freeze PPM;
13. calculate standardized common makeup gain;
14. only then branch to any phase experiment.

## 17. Items deliberately not frozen by this document

These require implementation/synthetic data before numerical freeze:
- epsilon_k construction values;
- robust-loss transition;
- exact probe durations/seeds/files;
- optimizer control-point spacing;
- regularization coefficients;
- hard positive/negative gain limits;
- experimental stopping tolerance;
- final makeup-gain formula.

The METHOD for determining each is frozen above; the numerical values are not to be guessed from room data or listening preference.
