# Gamma PPM Research Direction — Magnitude/Perception Branch

Status: research checkpoint; not yet executable specification
Date: 2026-09-20

## Scope decision

Gamma magnitude/PPM excludes generalized phase correction.

Gamma sequence for this branch:
RAW -> PHYSICAL MAGNITUDE LINE -> CLOSED-LOOP MAGNITUDE -> FREEZE MAGNITUDE -> PPM -> CLOSED-LOOP PPM -> MAKEUP GAIN -> FINAL MAGNITUDE/PPM

Any later phase work is a separate layer/branch with separate authority and acceptance tests.

## Repository inheritance

Preserve these established project principles:
- PPM objective is measured-versus-ideal perceptual residual with zero as the target.
- Full measured impulse response is the primary acoustic object.
- Fresh corrected-state measurements are required after material correction changes.
- L and R remain independent actuators; actual LR is stereo/summation evidence and, under the newer LR physical-line clarification, the stereo magnitude objective.
- PPM residual is not automatically inverse EQ.
- No arbitrary decay-time-to-EQ-dB rule.
- No generic equal-loudness bass shelf.
- Listening is validation/model-failure evidence, not target generation.
- Beta 12 is promising closed-loop evidence, but its historical dB-eq residual is not automatically the permanent Gamma PPM definition.

## Published research foundation

### Time-varying loudness / auditory front end

Primary family:
- Glasberg & Moore (2002), A Model of Loudness Applicable to Time-Varying Sounds.
- Moore, Glasberg, Varathanathan & Schlittenlacher (2016), A Loudness Model for Time-Varying Sounds Incorporating Binaural Inhibition.
- Moore, Jervis, Harries & Schlittenlacher (2018), Testing and refining a loudness model for time-varying sounds incorporating binaural inhibition.
- ISO 532-3:2023, Moore-Glasberg-Schlittenlacher method.

Supported architecture:
waveform -> outer/middle-ear transfer -> short-term spectral analysis -> auditory-filter excitation -> compressive specific loudness -> temporal smoothing/integration.

The 2016 model computes excitation on an ERB_N/Cam auditory-frequency axis and retains specific loudness before summation. The 2018 work refines temporal constants based on listening data.

Gamma should use this family as the auditory front-end basis, but must not claim ISO 532-3 certification unless conformance is actually established.

Research implementations useful for verification:
- Auditory Modeling Toolbox: glasberg2002 and moore2016.
- Malcolm Slaney et al. LoudnessModel Python implementation, based on Moore 2016 with Moore 2018 time constants.

### Perceived room decay / reverberance

Lee & Cabrera (2010) found that time-varying loudness decay predicts subjective RIR decay/reverberance better than conventional EDT/RT for their tested conditions and that listening level/background noise matter.

Lee, Cabrera & Martens (2012) found loudness-based decay parameters outperform related conventional reverberation parameters for music/singing stimuli and that listening level significantly affects reverberance.

Implication:
Temporal room behavior should enter PPM through the measured IR and auditory temporal model, not through an arbitrary post-hoc RT/EDT penalty.

### Low-frequency modal audibility

Fazenda, Stephenson & Goldberg (2015) measured modal-effect thresholds as a function of modal decay from 32-250 Hz. Thresholds are frequency dependent and differ between artificial and musical stimuli.

Implication:
Use these data as an external validation/sanity constraint for low-frequency temporal behavior, not as a decay->EQ conversion.

### Spectral distortion / excitation patterns

Moore & Tan (2003/2004) showed that perceived naturalness of spectrally filtered speech/music relates to spectral distortion and that an excitation-pattern-based model can predict naturalness ratings.

Implication:
Excitation-pattern differences are a defensible perceptual representation for spectral errors; Gamma should not assume ordinary FFT bins are perceptually independent.

## Important measurement limitation

The Gamma UMIK listening-position data are pressure measurements, not ear/HATS binaural measurements.

Therefore:
- do not claim true binaural PPM from these data;
- do not apply binaural-inhibition mathematics as though the UMIK were two ears;
- use the monaural/pressure-compatible auditory front end for measured L, R and actual LR evidence;
- treat true binaural modeling as a future measurement upgrade if HATS/ear measurements are acquired.

## Proposed Gamma PPM architecture

For a deterministic probe x(t):

y_measured(t) = x(t) * h_Gamma(t)
y_ideal(t)    = x(t) * h_ideal(t)

Pass both through the identical calibrated auditory model and retain frequency-time specific loudness:

N_measured'(Cam,t)
N_ideal'(Cam,t)

Do not sum across auditory frequency before the Gamma residual is formed.

The ideal comparator must represent the same intended acoustic operating level and Gamma physical spectral reference without the unwanted room/system behavior being tested.

## Major proposed improvement over historical dB-eq

Do not invent a universal analytic conversion from:
specific-loudness difference, decay time, or PPM residual -> EQ dB.

Instead treat PPM as a FORWARD perceptual objective.

Let c be the independent L/R magnitude-correction parameters allowed by physical correction authority.

For each candidate c:
1. predict/render the candidate acoustic result;
2. pass candidate and ideal through the same auditory model;
3. calculate a perceptual loss in the frequency-time specific-loudness domain;
4. constrain c by physical authority, boost/headroom, smoothness, speaker capability, cancellation protection and L/R independence;
5. choose a candidate that reduces perceptual loss;
6. deploy;
7. remeasure;
8. recompute PPM from the actual measured IR;
9. retain only measured improvement.

This turns residual->correction into a constrained inverse/optimization problem instead of assuming EQ = -PPM.

## Residual representation still to freeze

The key unresolved Gamma question is the exact perceptual loss/reduction from:
N_measured'(Cam,t) vs N_ideal'(Cam,t)

Candidates to test rather than assume:
- log-ratio of specific loudness with robust temporal aggregation;
- normalized difference relative to ideal specific loudness;
- separate steady/event/tail terms retained until final optimization;
- robust quantile/ensemble aggregation across deterministic probes;
- local equivalent-input-gain calibration, where a reported dB-eq value is defined by the electrical gain change in the ideal path required to produce an equivalent perceptual change.

No candidate is normative until it passes the synthetic validation suite.

## Probe-bank direction

Start small and deterministic.

Required probe classes should expose:
1. steady/broadband spectral balance;
2. known narrow/broad spectral errors;
3. onset/offset and temporal persistence;
4. low-frequency modal persistence;
5. amplitude modulation / time-varying behavior;
6. identity and known broadband gain.

Music can be used for ecological validation but should not define the target.

Freeze waveform files, random seeds, SPL calibration and hashes.

## Mandatory validation before real-room PPM authority

1. IDENTITY
Measured == ideal -> residual zero within numerical tolerance.

2. KNOWN BROADBAND GAIN
Known +/- gain produces correct direction and no unexplained spectral shape.
The real -3 dB Gamma calibration-cut experiment is the acoustic counterpart.

3. KNOWN BAND ERROR
Inject a known magnitude error in a controlled auditory region; model must localize it with expected sign and neighboring auditory-filter spread.

4. KNOWN TEMPORAL PERSISTENCE
Synthetic resonant decay at controlled frequencies/durations; model must detect increasing persistence monotonically where audibility is expected.

5. FAZENDA LF SANITY
Synthetic LF modes spanning the published decay-threshold region should show behavior qualitatively consistent with the frequency dependence of modal audibility. Do not fit the model to the paper by inventing EQ dB.

6. LEVEL DEPENDENCE
Repeat temporal tests at different calibrated SPLs. Any change must come from the auditory model, not hidden normalization.

7. CALIBRATION INVARIANCE
Compensating a known broadband gain must recover the underlying acoustic shape without false frequency-dependent residual.

8. CHANNEL INDEPENDENCE
Different injected L/R errors must not collapse into one shared correction.

9. LR CANCELLATION
A synthetic/real LR cancellation must not be interpreted as ordinary missing source energy requiring common boost.

10. CLOSED-LOOP IMPROVEMENT
A candidate selected by the PPM objective must reduce the objective after rerender; real-room acceptance additionally requires remeasurement.

## Decisions that can be frozen now

- Phase out of scope for Gamma magnitude/PPM.
- Use full measured IR upstream of auditory processing.
- Moore/Glasberg/Schlittenlacher family as auditory-front-end research basis.
- Retain frequency-time specific loudness before reduction.
- ERB_N/Cam auditory frequency organization.
- No arbitrary decay->dB mapping.
- No automatic -PPM EQ.
- PPM is a forward objective inside a constrained magnitude-only optimizer.
- Physical correction authority remains a hard gate around PPM actuation.
- Fresh remeasurement is required for acceptance.
- UMIK data do not justify true binaural claims.
- Published modal/reverberance work is validation evidence, not a target curve.

## Items still requiring explicit research/freeze before coding

1. Exact reference implementation/version of the Moore/Glasberg/Schlittenlacher front end.
2. Exact absolute-SPL calibration from REW/UMIK measurements into the auditory model.
3. Exact ideal-reference IR construction.
4. Exact deterministic probe bank and operating levels.
5. Exact frequency-time perceptual loss/reduction.
6. Exact treatment of near-zero ideal specific loudness.
7. Exact ensemble aggregation across probes/repeats.
8. Exact PPM stopping tolerance based on numerical/repeatability uncertainty.
9. Exact constrained optimizer objective and regularization.
10. Exact mapping between ERB-domain perceptual objective and realizable smooth L/R magnitude filters.
11. Exact makeup-gain metric after PPM closeout.

## Research references

- Glasberg & Moore 2002, JAES 50(5), 331-342.
- Moore et al. 2016, Trends in Hearing, DOI 10.1177/2331216516682698.
- Moore et al. 2018, JASA 143(3), 1504-1513, DOI 10.1121/1.5027246.
- ISO 532-3:2023.
- Lee & Cabrera 2010, Applied Acoustics 71(9), 801-811, DOI 10.1016/j.apacoust.2010.04.005.
- Lee, Cabrera & Martens 2012, JASA 131(2), 1194-1205, DOI 10.1121/1.3676602.
- Fazenda, Stephenson & Goldberg 2015, JASA 137(3), 1088-1098, DOI 10.1121/1.4908217.
- Moore & Tan 2003, JASA 114(1), 408-419, DOI 10.1121/1.1577552.
- Moore & Tan 2004, JAES 52(9), 900-914.
- Auditory Modeling Toolbox implementations: glasberg2002, moore2016.
- MalcolmSlaney/LoudnessModel Python research implementation.
