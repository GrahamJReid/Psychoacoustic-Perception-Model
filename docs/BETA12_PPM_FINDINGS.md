# Beta 12 — Measured PPM and Listening Findings

**Date:** 2026-09-11  
**Status:** Current listening and measured reference; experimental evidence, not a frozen general validation of PPM.

## Purpose

Beta 12 is the first measured-feedback PPM iteration after establishing a calibration-aware physical/acoustic zero. It is important because the filter was not hand-voiced from listening comments: the correction was derived from measured PPM residuals, rendered independently for left and right channels, re-measured, and then evaluated both objectively and by listening.

The current reference sequence is:

`raw acoustic system -> physical zero -> measure -> PPM residual -> independent L/R correction -> re-measure -> measured-feedback PPM iteration`

Beta 9.2 is the accepted physical-zero parent. Beta 11 is the first calibration-aware PPM pass. Beta 12 is the first measured-feedback PPM iteration.

## Architectural constraints preserved

- Left and right are separate acoustic systems and are solved independently.
- No shared frequency-dependent L/R correction curve is used.
- LR is interaction/summation/coherence evidence and a validation constraint, not source data for a common spectral correction.
- Equal global broadband makeup is permitted after independent spectral design; shared spectral shaping is not.
- Established independent phase architecture is preserved.
- Both boosts and cuts are allowed when physically justified.
- Cancellation-dominated regions receive reduced correction authority rather than automatic boost.
- Listening impressions are validation evidence only. They do not define target curves or coefficients.
- The measured result is ground truth.

## Beta 12 measurement set

The complete validation set consists of:

- L A / B / C
- R A / B / C
- LR A / B / C

Measurement conditions:

- REW V5.40 Beta 135
- UMIK-1 serial 7200498
- canonical upward microphone orientation with the matching 90-degree calibration
- 512k logarithmic swept sine
- -6.0 dBFS sweep level
- acoustic timing reference
- 48 kHz sample rate
- 131072-sample exported impulse responses
- no IR normalization
- no IR window
- not minimum phase
- measured response approximately 9.9 Hz to 20 kHz

## Closed-loop measured result

The key result is that Beta 12 improved the **measured stereo PPM residual** relative to measured Beta 11.

For approximately 150 Hz–16 kHz:

| Metric | Beta 11 measured | Beta 12 measured |
|---|---:|---:|
| Mean absolute stereo PPM residual | 0.422 dB-eq | **0.357 dB-eq** |
| 95th percentile | 0.972 dB-eq | 1.011 dB-eq |
| Worst residual | 2.087 dB-eq | **1.145 dB-eq** |

Thus Beta 12 reduced mean absolute stereo PPM error by roughly 15% and nearly halved the worst main-band residual. The 95th percentile did not improve, so the result is not uniformly better by every statistic. This distinction should be preserved rather than reducing the result to a single success number.

Across approximately 35 Hz–18 kHz, mean absolute stereo PPM residual also fell from about 0.499 to 0.422 dB-eq. Low-frequency cancellation regions remain a significant limitation.

## Selected measured residual changes

Approximate stereo PPM changes from measured Beta 11 to measured Beta 12 include:

- 170 Hz: -0.738 -> -0.156 dB-eq
- 213 Hz: +0.486 -> +0.438 dB-eq
- 262 Hz: +0.304 -> +0.185 dB-eq
- 315 Hz: -0.324 -> -0.090 dB-eq
- 374 Hz: -0.178 -> -0.267 dB-eq
- 440 Hz: +0.426 -> +0.077 dB-eq
- 512 Hz: +0.093 -> approximately 0 dB-eq
- 1 kHz: +0.647 -> +0.582 dB-eq
- 2.08 kHz: -0.920 -> -0.971 dB-eq
- 4.06 kHz: -1.014 -> -1.145 dB-eq
- 14.6 kHz: +2.087 -> -0.917 dB-eq

The 14–15 kHz residual was strongly corrected but crossed through zero and overshot. This is useful closed-loop evidence for future optimizer design.

## Low-mid finding

Beta 11 visually appeared elevated around roughly 200–300 Hz. The measured PPM evidence showed that this could not safely be treated as a single broad shared EQ problem.

For example, the independent channel solution around the low mids required materially different L/R actions. Around 315 Hz, one channel could require attenuation while the other required positive correction. LR alone would obscure this distinction.

Beta 12 substantially reduced several stereo PPM residuals in this region without hand-voicing a broad low-mid cut. This is an important demonstration of why the independent-channel architecture must remain mandatory.

## Listening finding

After the objective Beta 12 filter was produced and measured, the listening response was unusually strong. Descriptions included:

- "crazy smooth"
- "enveloping"
- "so pleasing"
- "open all the way through the spectrum"
- substantial low-end weight without the presentation feeling sterile
- a subjective smoothness compared to the imagined ease/liquidity of a tube or high-end hi-fi system
- a very strong emotional response to music

These observations were **not used to derive Beta 12** and must not be converted into a house curve, warmth coefficient, or manual voicing rule. Their significance is as post-hoc validation evidence: a filter derived through the PPM closed loop both reduced measured perceptual residual and produced a striking listening result.

The listening result also challenges an earlier assumption that a neutral/mastering presentation should necessarily sound thin or sterile. This is a hypothesis generated by the experiment, not a new target definition: perceptual neutrality may retain substantial low-frequency weight and subjectively high smoothness when spectral and temporal discontinuities are reduced.

## What Beta 12 does and does not establish

Beta 12 is strong evidence **within this system** that the PPM approach is worth continued investigation. It does not establish that the current PPM mathematics are universally correct, nor that the result will transfer to other rooms, speakers, levels, or listeners.

The scientifically important next question is predictive transferability: can the PPM mathematics be frozen before listening, applied to another corrected acoustic system, and repeatedly reduce measured PPM residual while producing a corresponding perceptual improvement?

A useful external comparison is therefore:

1. establish a genuinely flat Dirac-corrected state;
2. measure that state using the same canonical L/R/LR protocol;
3. treat the measured Dirac-flat system as that correction engine's physical/mechanical zero;
4. compute PPM from the actual measured Dirac impulses;
5. derive PPM target departures without changing the psychoacoustic model to accommodate Dirac;
6. compare Dirac flat, Dirac + PPM-derived target, and Beta 12.

If Dirac supports independent channel targets, L/R PPM-derived target departures should remain independent. If it forces a common target, that experiment must be explicitly labeled an approximation rather than silently averaging the channels.

## Current reference policy

Beta 12 should be preserved as the current measured/listening reference. A later candidate should not replace it merely because one modeled metric improves. A successor should have a defensible measured PPM case and survive direct listening comparison.

A discrepancy between improved modeled metrics and degraded listening would itself be valuable evidence of a missing component in the current PPM model.

## Optimizer implication discovered after Beta 12

A naive next iteration that simply drives the remaining independent mono PPM residuals harder is not sufficient. An internal experimental continuation predicted worse stereo PPM despite stronger mono optimization.

The next optimizer should therefore retain two **independent** L/R correction curves while solving them simultaneously against a stereo PPM objective. Mono PPM, repeatability/physical confidence, correction magnitude/smoothness, and cancellation-dominated regions should act as constraints or regularizers. This is not permission for shared spectral correction: L and R remain separate optimization variables.

## Current interpretation

The strongest finding is not that Beta 12 "sounds good." It is that an independently derived, calibration-aware, measured-feedback PPM correction produced a real reduction in measured stereo perceptual residual and was followed by an unusually strong subjective result without having been tuned toward that description.

That combination is sufficient to justify treating PPM as a serious experimental method and Beta 12 as the current reference, while preserving the distinction between promising single-system evidence and general validation.