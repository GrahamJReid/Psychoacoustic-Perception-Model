# PPM acceptance tests

Tests are the project's regression memory. A new implementation is not trusted because its graph looks plausible.

Mandatory acceptance tests:

1. **Identity** - ideal/identity IR should produce PPM approximately 0 in every supported band.
2. **Known gain** - known broadband gain produces correct sign and approximately correct behavior.
3. **Known band error** - a controlled +3 dB error around 170 Hz produces a localized positive residual.
4. **Bass sanity** - reduced hearing sensitivity at low frequency must not create an automatic preference bass shelf.
5. **Channel independence** - changing one source channel must not silently alter the other channel's source correction.
6. **Temporal persistence** - longer audible persistence must change the time-resolved perceptual result when supported by the auditory model.
7. **Calibration invariance** - equivalent physical states represented in different file-level calibration frames must not create false PPM differences.
8. **Closed-loop improvement** - accepted candidate correction must move recomputed PPM toward zero; correction is not assumed to equal `-PPM`.
9. **Frozen regression** - known fixtures reproduce frozen expected outputs within explicit tolerances.
10. **Acoustic-baseline integration** - broad stable excess receives correction authority and is driven to <= +1 dB above the line; a narrow spatially unstable feature does not become mandatory flat-EQ; PPM may override the baseline only with explicit modeled evidence.

Each test should state whether its tolerance comes from numerical precision, a published model requirement, or a PPM engineering decision.
