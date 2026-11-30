# PPM / SIGMA — three-scale magnitude correction addendum
Date: 2026-11-29 | Checkpoint: SIGMA V60 / V61

Companion to [DELTA26/27 three-scale checkpoint](DELTA_three_scale_full_band_correction_checkpoint.txt). This is an extension, not a replacement of the historical DELTA record. Scope: ATC SCM20 ASL MK2, Mytek Brooklyn DAC, no subwoofers.

## Objective and retained architecture
Evaluate 20 Hz–20 kHz with a horizontal macro target (no intentional tilt for SIGMA). This differs from DELTA's more general natural-contour objective. Preserve the three nested representations: macro residual = macro response minus target; regional residual = regional minus macro; fine residual = fine minus regional. Combine into one transfer rather than blindly stacking unrelated EQ passes. Macro correction may cut or boost; regional and fine correction primarily attenuate positive excess. Do not invert deep cancellations. Resolution and authority decrease toward the high frequencies, but full-band tonal evaluation remains mandatory. The historical DELTA bandwidth schedule remains a useful starting point, not a universal psychoacoustic law.

## Amendments and rationale
1. **Auditory bandwidth:** use ERB-informed bandwidths as a candidate refinement to the frequency-dependent fine and regional scales. Auditory bandwidth informs resolution, not a new target curve or a claim of validated loudness neutrality. Preserve broad HF energy; narrow position-dependent teeth should not accumulate into an artificial rolloff.
2. **Scale-specific spatial confidence:** evaluate repeatability and persistence separately at macro, regional and fine scales. The recovered raw SIGMA archive includes central A/B/C repeats and positions six inches left/right. Treat repeats as repeatability evidence, not independent spatial locations. Prefer persistent excess; reduce authority for moving interference features. Check microphone geometry and calibration before EQ.
3. **Temporal confidence:** use measured impulse and decay evidence to distinguish persistent resonant excess from short-lived interference. Require stronger evidence for positive gain, especially in bass. Direct/early/late decomposition is a proposed further refinement; late-energy proxies do not establish complete separation. EQ cannot independently remove reflections without affecting direct sound.
4. **Stereo integrity:** independently correct L/R, then jointly evaluate shared stereo tonal balance. For corrected complex responses A and B, evaluate individual powers, coherent power |A+B|², incoherent power |A|²+|B|², and intermediate correlation using P = |A|²+|B|²+2 Re(rho A conj(B)), with |rho| <= 1. Use consistent input normalization and reference levels; these are signal-model diagnostics, not a complete binaural perceptual model. Check predicted raw coherent sum against measured LR where timing is trustworthy. Do not enforce incompatible flatness targets or inflate individual energy to hide a coherent null. Coherent stereo macro balance remains a priority outside genuine cancellations.
5. **Minimum intervention:** compare candidates on identical raw data, reference levels and masks. Penalize unnecessary gain, spectral roughness, filter complexity, group delay and ringing. Monitor electrical and predicted acoustic impulse behavior, headroom and absolute as well as normalized late energy. Prefer the less intrusive candidate when improvements are below measurement repeatability. Broadband makeup is allowed and must be distinguished from selective boost.
6. **Phase policy:** minimum-phase magnitude realization only for current SIGMA; no independent excess-phase correction, all-pass alignment or artificial delay matching. Minimum-phase EQ still changes phase, so monitor relative phase and summation. Accept the large bass cancellation rather than trading naturalness for a prettier graph. Prior phase experiments were reported to sound artificial or ghosted. Physical geometry/treatment is the preferred future avenue.
7. **Validation:** rotate held-out spatial positions when comparing methods; avoid leakage from a foundation already fitted to all positions. A/B/C repeats should be grouped when testing spatial generalization. Refit from raw data within each fold for genuinely independent validation. Report cancellation masks, all-band residuals and low-mid regional ceiling separately from RMS; do not hide remaining peaks behind averages. Reopen rendered WAVs, check sample-rate equivalence, headroom, channel mapping and configurations. Confirm with fresh REW L/R/LR at listening position and level-matched listening.

## Experimental checkpoint
V58/V59 used the older October raw pair; V60/V61 use the recovered multi-position SIGMA dataset. V59 illustrated the danger of imposing individual/incoherent flatness as rigid targets at the expense of coherent HF balance. V60 is the established listening reference. V61 is the current promising challenger, with auditory bandwidth, scale-specific confidence, partial-correlation evaluation and regularization reported as experimental additions.

Session-reported predicted metrics (dB, same recovered dataset; not independently re-audited for this addendum):

| Metric | V60 | V61 |
|---|---:|---:|
| Coherent stereo macro RMS | 0.346 | 0.258 |
| Individual macro RMS | 0.711 | 0.654 |
| Incoherent macro RMS | 0.667 | 0.609 |
| Offset-position macro RMS | 0.590 | 0.493 |
| Central low-mid regional maximum excess | -0.026 | -0.044 |

Reported incremental selective gain V61 vs V60: approximately -0.65 to +1.46 dB. Macro metrics exclude major cancellation regions; the low-mid ceiling is an aggregate, not a guarantee for every position. V61 rotating tests inherit V60's prior exposure to all five sets and therefore are not fully independent. Fresh corrected acoustic measurements remain outstanding.

Listening evidence: V60 restored previously missing high-frequency energy and sounded better; V61 was described as closer to the LCD-XC and enjoyable. This is subjective evidence, not proof of headphone-equivalent response or objective neutrality. Retain V60 as the control and V61 as the current listening candidate. Do not replace either solely because a new optimizer improves a numerical score.

## Acceptance rule
The flattest acoustically meaningful response with the least audible intervention. Preserve full-range openness, low-mid clarity, natural transients and stereo integrity. Further changes require evidence beyond numerical improvement alone. This addendum records design decisions and experimental status; it does not modify production code or certify the filters.


## Superseding SIGMA amendment — bidirectional three-scale magnitude correction (V71 onward)

The user explicitly requires a horizontal full-band target, zero persistent correctable positive excess, and restoration of correctable deficits. This supersedes the earlier regional/fine attenuation-only policy for SIGMA, not the historical DELTA checkpoint.

| Scale | Negative gain | Positive gain |
|---|---|---|
| Macro | Broad excess attenuation | Broad deficit restoration |
| Regional | Regional density attenuation | Persistent regional deficit restoration |
| Fine | Local peak attenuation | Local deficit restoration only with strong acoustic evidence |

Use the historical frequency-dependent bandwidth schedules as the baseline. All six mechanisms share one target. Decompose nested responses M, R, F into M-T, R-M, F-R; these telescope to F-T. Structural residuals guide allocation of correction, but absolute deviations M-T, R-T, F-T determine acceptance. Do not independently invert all three absolute residuals and sum them. Jointly optimize and recalculate the actual smoothed acoustic power after every update, including minimum-phase realization and complex stereo summation. Broad gain must not be defeated by an unnecessarily restrictive finer-scale intermediate constraint; solve the final combined response.

### Confidence and feasibility
Positive gain requires stronger spatial, temporal, and physical evidence than cuts, especially at fine scales. Identify cancellations using aligned complex L/R, coherent versus incoherent power, position dependence and impulse evidence. Do not classify a whole frequency band as uncorrectable without evidence. Protect true nulls, driver excursion, distortion and headroom; document uncertainty and unresolved feasibility. Use scale-specific confidence and preserve the direct sound. No independent phase correction. A single fixed filter cannot guarantee exact flatness at every position or simultaneously satisfy incompatible coherent and individual targets.

### Mandatory optimization and acceptance protocol
- Read this addendum and the original DELTA checkpoint before each new design; consult temporal-confidence and macro listening checkpoints as relevant. Keep a known-good listening control (V61 for resolution; V66/V68 for reported openness and upper macro balance).
- Use raw multi-position measurements and exact rendered reference filters. Group central repeats, evaluate offsets separately, and use independent held-out positions where possible.
- Fix the tonal reference convention before optimization. Separate uniform makeup/headroom gain from frequency-selective gain. Never claim a ceiling pass merely because playback level decreased. Individual and coherent reference levels must be consistently defined, not assumed identical in SPL.
- Evaluate macro, regional and fine absolute errors across 20 Hz–20 kHz for individual L/R and coherent stereo, with incoherent and partial-correlation diagnostics. Report worst positive and negative correctable deviations, frequencies, masks and spatial aggregation; median/RMS alone is insufficient.
- Aim for zero persistent correctable positive excess, particularly bass through mids, and zero correctable deficits. Numerical tolerances must be explicit and distinguished from measurement uncertainty. Previously proposed engineering tolerances were 0.1 dB macro, 0.2 dB regional, 0.25 dB fine; these are not permission to stop removing demonstrably correctable excess. Preserve upper-band macro balance.
- Use constrained or minimax joint optimization; prioritize feasibility of the full objective, then minimize intervention. Test alternative solver settings internally rather than asking the user to audition each failed numerical iteration. If constraints conflict, identify and quantify the conflict; do not claim exact feasibility without evidence.
- Reopen actual FIR WAVs and validate the final combined response, channel mapping, headroom, minimum-phase behavior, ringing, group delay, and all eight Roon sample rates plus Camilla configuration. Report unimplemented checks explicitly. Fresh REW and matched-level listening remain necessary for acoustic validation.

### V62–V70 lessons (session-reported, not independently re-audited here)
V64 emphasized excess removal; V66 introduced bidirectional correction and was reported less stuffy. V68 restored upper macro balance but retained low-frequency excess. V69/V70 reduced lower-band excess but uniform headroom attenuation initially obscured the true level-matched residual. V70 reported +0.511 dB fine excess in the central stereo prediction, with independent speaker ceilings and temporal confidence not validated. These are intermediate candidates, not certified solutions. Do not repeat the pattern of delivering an intermediate filter as a completed solution.

This amendment specifies the intended algorithm and acceptance contract. It does not certify existing filters, implement the solver, or guarantee that the physical room can meet every constraint.
