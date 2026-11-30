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


## Current governing checkpoint — V74/V75, 2026-11-29

**V75 is the new preferred listening reference.** This section supersedes the V71 bidirectional fine/regional restoration policy and strict numerical acceptance priority above. Preserve those earlier sections as experimental history. Before any new SIGMA design, read this section, the original DELTA three-scale checkpoint, and DELTA29 temporal-confidence checkpoint.

### Listening evidence and revised architecture
V73 pursued zero excess at all three scales for central averaged L/R/LR but was reported to sound "sort of phasey and weird." The user suspected positive gain. This is a listening observation, not proof that boosts alone caused the problem; sharp cuts and boosts both change minimum-phase group delay. V74 returned to restrained correction and was reported to sound pretty good, with bass slightly too attenuated. V75 preserved V74 and restored broad bass energy; the user reported "This is probably the best filter we have made."

| Scale | Negative correction | Positive correction |
|---|---|---|
| Macro | Yes | Yes, smooth, restrained, confidence-gated |
| Regional | Yes | Disabled by default; only a future controlled experiment if justified |
| Fine | Yes | Disabled |

Retain independent L/R correction, full-band frequency-dependent resolution, coherent and incoherent stereo diagnostics, spatial confidence, and DELTA29 decay-dependent suppression of positive macro gain. No separate phase correction, all-pass, artificial alignment, or inversion of major cancellations. Keep a horizontal macro target, but prioritize temporal integrity and naturalness over forced local flatness. Persistent excess remains a diagnostic and correction objective, not permission for arbitrarily sharp EQ. Do not trade broad HF balance for lower peak metrics.

### V74 design and V75 controlled change
V74 was reported as a raw-data rebuild, with no V73 coefficients carried forward, 18 candidate settings, macro boosts limited to 1.5 dB before uniform gain adjustment, regional/fine cuts only, and DELTA29 temporal confidence. V75 was reported as the exact V74 foundation plus a smooth shared bass-only macro transfer, with about 2.9 dB maximum incremental lift and a smaller upper-bass adjustment. It preserves the individual correction and relative L/R phase relationship; the common minimum-phase transfer can still change absolute phase. The major 60–100 Hz stereo cancellation was not targeted for inversion. The V75 incremental boost is a specific bass-restoration experiment, not a new universal boost cap.

Session-reported numerical results (not independently re-audited for this documentation update):

| Metric | V73 | V74 | V75 |
|---|---:|---:|---:|
| Maximum absolute electrical group delay, 20 Hz–20 kHz, worst channel | 306 ms | 14.95 ms | 14.42 ms |
| Mixer gain | — | -3 dB | -3 dB |

V74 was reported to reduce worst-channel normalized late electrical energy by approximately 98% versus V73. V75 increased late energy slightly versus V74 but remained substantially below V73. Reported magnitude change V75 versus V74 above 300 Hz was less than 0.00005 dB. Eight Roon sample rates were reported verified for both V74 and V75.

Predicted stereo macro deviations relative to the horizontal reference:

| Frequency | V74 | V75 |
|---|---:|---:|
| 20 Hz | -3.74 dB | -1.37 dB |
| 25 Hz | -2.83 dB | -0.81 dB |
| 30 Hz | -2.07 dB | -0.44 dB |
| 35 Hz | -1.62 dB | -0.33 dB |
| 40 Hz | -1.48 dB | -0.48 dB |
| 45 Hz | -1.65 dB | -0.87 dB |

V74 reported stereo macro deviations of -0.058 to +0.003 dB at 2–6 kHz and -0.316 to +0.115 dB at 6–18 kHz. V75 was intended to preserve this balance. Remaining local excess and deficits are accepted provisionally rather than aggressively corrected. Electrical group delay is a diagnostic, not by itself proof of audibility or acoustic transparency.

### Reproducibility and next steps
Preserve the exact V75 packages as the listening control, V74 as the bass-only comparison control, and V73 as a rejected aggressive-correction experiment. Artifact names: SIGMA_75_PPM_MP_ROON_MULTIRATE.zip, SIGMA_75_PPM_MP_Camilla_96k.zip, SIGMA_75_PPM_MP_bass.png, SIGMA_75_PPM_MP_comparison.png; V74 additionally has SIGMA_74_PPM_MP_audit.txt and SIGMA_74_PPM_MP_solver.zip. These names identify session artifacts, not files committed by this documentation change.

Do not redesign V75 merely to improve a graph. First establish repeatable listening evidence and fresh REW L/R/LR measurements at unchanged geometry and matched playback level. For future changes, isolate one variable, compare against exact V75, and verify rendered WAVs, sample-rate equivalence, headroom (including bass excursion limits), relative phase, electrical and predicted acoustic impulse behavior, absolute and normalized late energy, and full-band three-scale residuals. Report any unverified checks. Do not assert that the room is perfectly flat or that the mechanism behind the subjective improvement has been proven.

The governing objective remains the flattest acoustically meaningful response with the least audible intervention. V75 is the preferred listening reference, not a certified final acoustic solution.
