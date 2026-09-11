# Raw Measurement to Physical Zero

Status: **validated workflow / math still to be formalized**  
Validation state: **BETA9, 2026-09-11**

## Purpose

This document records the Stage-A procedure that successfully transformed the raw in-room measurements into a nearly horizontal acoustic response before applying PPM.

The purpose of Stage A is not to create a preferred target curve. It is to establish a physically normalized acoustic reference: a horizontal **physical zero** wherever the measured system is demonstrably correctable. PPM is applied only after this state has been measured and validated.

This document intentionally separates two things:

1. the **validated architecture and operating procedure**, which should be preserved; and
2. the exact optimizer mathematics and thresholds, which remain implementation details to be formalized later.

## Non-negotiable channel rule

Left and right are two separate acoustic systems.

- Derive the LEFT correction from LEFT measurements.
- Derive the RIGHT correction from RIGHT measurements.
- Never derive one frequency-dependent correction curve and apply it to both channels.
- LR is interaction/summation evidence and a constraint on the two independent solutions; it is not source data for a shared spectral correction.
- Equal global broadband headroom may be applied to both channels. This is not a shared spectral correction.

This rule is fundamental.

## Measurement set

The preferred center-position source set is:

- L x3
- R x3
- LR x3

The microphone remains fixed for all nine measurements.

Additional spatial measurements around the listening position are valuable for classifying stability/correctability, but they do not replace independent center L and R source measurements.

Measurements must retain the full impulse response, not only an exported magnitude trace. Magnitude, phase, timing and decay evidence may all be needed.

## Stage-A target

The target is a horizontal acoustic line, called **physical zero**.

The line is not:

- a house curve;
- an equal-loudness contour;
- a bass shelf;
- a PPM target;
- a listening-preference curve.

Broad, stable and physically correctable excess should land on the line rather than being intentionally left above it.

If the available response/headroom makes the initially chosen line impractical, lower the line. Do not preserve an arbitrary line by forcing unsafe or physically unsupported boost.

## Deficits and nulls

There is no blanket rule that every deficit must be left alone, and there is no blanket rule that every deficit should be filled.

Classify the mechanism first.

A deficit may be correctable when independent L/R measurements, repeats, spatial evidence and the impulse response show that it is a stable source/system deficiency and that reasonable gain can move it predictably.

A deficit should normally be protected when evidence shows cancellation or spatial instability. An important validated example is the BETA9 region around 90-100 Hz: the individual L and R responses remained healthy while LR dropped strongly. That is summation/cancellation behavior, not simply missing source energy. Increasing both speakers there would attack the wrong mechanism.

## Validated workflow

### 1. Acquire raw measurements

Measure independent L, independent R and LR repeats at the listening position. Preserve the full impulse responses.

### 2. Construct independent acoustic transfer functions

Build a robust estimate of the LEFT acoustic system from the L repeats and a separate robust estimate of the RIGHT acoustic system from the R repeats.

Do not collapse them into a common magnitude response.

### 3. Retain established objective phase correction

If a validated phase layer already exists, preserve its LEFT and RIGHT phase independently while solving Stage-A magnitude residuals.

Magnitude-only residual stages should therefore be implemented as real-positive frequency-domain multipliers on the accepted per-channel phase architecture.

Do not introduce a new arbitrary phase inverse during a magnitude-normalization pass.

### 4. Choose physical zero

Determine a horizontal line that the broad response can reach primarily by attenuation and only by defensible boost where physical evidence supports it.

The line may be lowered when necessary.

### 5. Solve L and R independently

Find frequency-dependent gains G_L(f) and G_R(f) for the two raw acoustic paths.

Conceptually, with complex raw transfer functions H_L(f) and H_R(f), the predicted stereo acoustic result is

```text
H_LR,pred(f) = G_L(f) H_L(f) + G_R(f) H_R(f)
```

where G_L and G_R are independent real-positive magnitude operators during a magnitude-only stage.

The objective is to make the broad/smoothed magnitude of the complex LR sum approach the horizontal physical-zero line while respecting the evidence and constraints for each individual channel.

The important point is not a particular optimizer: **the LR result is produced by the complex sum of two independently controlled acoustic systems.**

### 6. Use LR as a constraint, not a common correction source

Measured LR is used to check whether the independently corrected L and R systems sum as intended.

When an LR feature is caused mainly by one channel, modify that channel if the evidence supports correction. When an LR deficit is cancellation-dominated, do not treat it as missing energy that both channels should fill.

### 7. Render FIR and measure the actual result

Prediction is never sufficient for acceptance.

Render the independent L/R FIR, deploy it in the real playback chain, and remeasure.

The measured acoustic result is ground truth.

### 8. Calibrate forward-model error without abandoning the raw source model

This was the critical lesson from the BETA7 -> BETA8 -> BETA9 development sequence.

A corrected-state measurement should not simply replace the original raw L/R measurements as the acoustic source model. Instead, use the corrected measurement to learn how the raw forward model differs from reality.

For a subsequent candidate, the successful closed-loop prediction form is conceptually:

```text
Predicted measured NEW
    = Actual measured PARENT
    + [Raw-model(NEW coefficients) - Raw-model(PARENT coefficients)]
```

The bracketed term is a **differential transfer prediction** computed from the original raw independent L/R acoustic model.

This avoids mixing old and current absolute SPL coordinates and retains the ability to generate future corrections from the original raw measurements.

The corrected-state measurement is therefore calibration/validation evidence, not a replacement raw acoustic system.

### 9. Close only the remaining correctable residual

Once most of the spectrum has landed, do not redesign successful regions merely because another region remains imperfect.

BETA9 is an example: BETA8 had already landed the broad mid/high response, so BETA9 changed only the remaining low-frequency excess and deliberately protected the already successful region.

### 10. Validate with repeated L/R/LR measurements

Before declaring Stage A complete, measure at least:

- L x3
- R x3
- LR x3

Confirm repeatability, independent-channel behavior and stereo summation.

If the result is stable and remaining deviations are predominantly cancellation/spatial phenomena rather than safely correctable broad excess, stop Stage A rather than over-optimizing the graph.

## BETA9 validation result

BETA9 was accepted as the Stage-A endpoint after a fresh nine-measurement center validation set.

The important qualitative result was:

- the broad LR response from roughly 150/180 Hz through the upper audible range became nearly horizontal under the project's psychoacoustic display/analysis view;
- the previous low-frequency broad excess was substantially reduced;
- the approximately 90-100 Hz LR depression remained while the individual L and R responses were healthy, confirming a stereo cancellation mechanism rather than simple missing energy;
- repeated L, R and LR measurements were highly consistent;
- further correction of the cancellation-dominated low-frequency structure was judged less defensible than stopping Stage A.

Exact validation metrics should be regenerated from the archived BETA9 measurement set when the analysis code is formalized rather than hard-coded here as permanent specification thresholds.

## What BETA7-BETA9 taught us

The failed/partial passes were useful because they exposed several rules that should not be forgotten:

- A forward model that predicts an extremely flat result is not trustworthy until the deployed acoustic measurement confirms it.
- A common spectral correction applied to L and R is architecturally wrong for this system.
- Old raw measurements can remain useful when the acoustic setup is unchanged, but the deployed result must still be closed-loop measured.
- Corrected-state measurements are especially valuable for estimating forward-model bias.
- Differential prediction from the original raw model is more robust than treating a corrected LR measurement as the new source transfer function.
- Once a frequency region is validated, subsequent passes should be scoped so they do not disturb it unnecessarily.
- Cancellation must be distinguished from a correctable source deficit before boost is considered.

## Mathematics still to formalize

The architecture above is validated. The following implementation details are **not yet frozen** and should be worked out explicitly before being treated as specification:

- robust complex averaging/alignment of repeated impulses;
- exact broad-response smoothing kernel used by the optimizer;
- physical-zero line estimator;
- objective function and weighting for independent G_L and G_R;
- channel-allocation regularization;
- spatial-stability/confidence metric;
- cancellation/coherence classifier;
- allowed boost authority and headroom rule;
- regularization/smoothness constraints;
- exact closed-loop bias estimator;
- numerical acceptance thresholds for Stage-A completion.

Do not silently turn temporary BETA-series tuning values into permanent PPM specification constants.

## Relationship to PPM

Stage A and PPM have different jobs.

Stage A asks:

> What physically defensible L/R correction makes the acoustic system a horizontal reference?

PPM then asks, from the newly measured Stage-A impulse responses:

> Relative to an ideal reference, what spectral balance would a human perceive from the complete measured impulse behavior?

The final PPM target is PPM = 0. It is not required to remain microphone-flat if the perceptual model demonstrates a justified departure.

Therefore the correct sequence is:

```text
RAW L/R/LR
    -> independent physical normalization
    -> closed-loop validation
    -> accepted Stage-A physical zero
    -> fresh corrected-state measurement
    -> PPM analysis
    -> perceptual correction toward PPM = 0
```

## Reproducibility rule

When this project later needs to turn a fresh raw room measurement into a straight physical line, start from this document rather than reverse-engineering a previous FIR.

The permanent principle is:

**Raw independent L/R transfer functions define the acoustic systems; LR constrains their complex interaction; real measured corrected states calibrate the forward model; and every accepted result is closed-loop validated.**
