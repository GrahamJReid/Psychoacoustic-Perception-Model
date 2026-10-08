# PPM DELTA45 — Full-range macro tonal-balance listening checkpoint
Date: 2026-10-08
Status: PROMISING LISTENING CANDIDATE; NOT A VERIFIED FINAL TARGET

## Purpose
Preserve the D39 -> D45 tonal-balance experiment and the reasoning for testing a gently descending in-room macro contour. The user reported that D45 sounded “a bit more natural,” “more spacious,” and later “way more natural.” These are preliminary listening observations, not objective proof of an ideal target.

## System and listening context
- Music: Roon convolution -> Mytek Brooklyn DAC -> ATC SCM20ASL Mk2 active monitors, without cinema subs.
- CamillaDSP is used for measurements, NOT the normal music playback path.
- Typical music listening level tops out around 70 dBA (exact averaging/peak metric to confirm).
- Goal: natural, spacious, open, fast, mastering-oriented sound, with extended but unbloated bass and no recurring upper-mid hardness.

## Measurement context
- Reference comparison: calibrated REW D39 L/R SPL measurements from 2026-09-30.
- Broad 2-octave-FWHM log-frequency smoothing, each channel normalized to its own 1 kHz:
  - L: 315 Hz -1.5 dB, 500 Hz -0.9 dB, 3 kHz +1.1 dB, 4 kHz +1.1 dB.
  - R: 315 Hz -0.9 dB, 500 Hz -1.0 dB, 3 kHz +1.0 dB, 4 kHz +1.0 dB.
- This suggests a lower-mid depression and broad 2–5 kHz presence rise relative to 1 kHz, not a uniformly descending broad response.
- Earlier 1/3-octave D39 measurement estimates at 30 Hz: L ~60.9 dB, R ~62.7 dB; at 63 Hz: L ~64.9 dB, R ~65.1 dB. These indicate measurable 30 Hz in-room output, but do NOT establish maximum clean output, distortion, headroom, or a reliable 30 Hz extension specification. Verify from source REW files and calibrated measurement conditions before citing as authoritative.
- A measured SPL curve is not itself a perceptual loudness target. A louder measurement does not necessarily change normalized speaker response in the linear operating range, but listening level can change perceived spectral balance through equal-loudness effects.

## Method and connection to existing PPM architecture
Read alongside:
- DELTA_three_scale_full_band_correction_checkpoint.txt
- DELTA29_research_tapered_temporal_confidence_checkpoint.txt
- PPM_DELTA29_REFERENCE_SHEET.txt

Three-scale model:
1. Fine: frequency-varying smoothing (~1/48 octave at 20 Hz, progressively ~1/3 at 16–20 kHz), positive-excess attenuation only.
2. Regional: ~1/12 octave at 20 Hz, progressively ~1 octave at 20 kHz, positive-excess attenuation only.
3. Macro: ~1-octave measured shape against ~2-octave target; gently bidirectional, with decreasing authority toward high frequencies. This is the layer intended to set broad tonal balance.

D45 was described and delivered as a **macro-only voicing experiment built on the D39 stereo FIR**. D39 fine/regional magnitude work and phase were intended to remain unchanged. It was NOT a fresh three-scale rebuild from uncorrected Mytek measurements and should not be described as such.

The earlier D29 temporal-confidence rule reduces *positive macro restoration* around 50–350 Hz when low-frequency decay is persistent, especially 200–250 Hz. D45 added no new temporal suppressor; D39's existing processing was retained. Thus D45 is not proof the original D29 temporal protection should be permanently bypassed. A clean future rebuild should assess temporal confidence with the current measurement geometry and target.

## D45 added magnitude correction relative to D39
These are correction values, NOT the measured resulting acoustic response. Values are from the previously delivered D45 audit; verify against FIR and REW before making a final model claim.

| Hz | Left dB | Right dB |
|---:|---:|---:|
| 20 | +0.26 | +0.15 |
| 30 | +0.82 | +0.45 |
| 40 | +0.75 | +0.45 |
| 63 | +0.35 | +0.21 |
| 100 | +0.16 | +0.05 |
| 160 | +0.12 | +0.04 |
| 200 | +0.09 | +0.05 |
| 250 | +0.09 | +0.08 |
| 315 | +0.11 | +0.10 |
| 400 | +0.12 | +0.12 |
| 500 | +0.10 | +0.10 |
| 630 | +0.08 | +0.08 |
| 1000 | -0.01 | -0.01 |
| 2000 | -0.43 | -0.43 |
| 4000 | -0.75 | -0.75 |
| 8000 | -1.00 | -1.00 |
| 12000 | -1.15 | -1.15 |
| 16000 | -1.22 | -1.22 |
| 20000 | -1.25 | -1.25 |

Interpretation: slight reinforcement of usable bottom octave; near-zero additional change across most of 100–630 Hz; progressively less upper-mid and treble energy. This is NOT a uniform linear-in-dB/octave acoustic target, nor evidence that the actual in-room result is a straight tilt. No extra low-mid hump was intentionally added.

## Listening observations
Chronological user reports:
- “So far I am liking the way it sounds I think people may be onto something with a subtly tilt downward”
- “It sounds a bit more natural I would say more spacious”
- “Yeah I feel like this sounds way more natural”

Working hypothesis: D39's broad presence-to-lower-mid relationship may have been too forward at the user's preferred playback level. A gently descending macro contour may better preserve perceived timbre and recorded space. Alternatives include perceived brightness and level differences; listening alone cannot establish cause.

The user also raised a perceptual principle: an appropriate amount of spectral masking and support may be part of natural balance. Distinguish masking from harmonic/spectral integration. A system target should aim not to impose a recurring spectral signature on diverse recordings; do not attempt to equalize program-dependent masking from room measurements alone.

## Playback / distribution
- Deliver ONE listening variant at a time, not multiple protected/unprotected packages.
- Roon is the actual music path. Supply a Roon Convolution ZIP containing sample-rate-matched stereo FIR WAV files and configuration, not only a 96 kHz CamillaDSP WAV.
- D45 Roon package previously supplied for 44.1, 48, 88.2, 96, 176.4, 192, 352.8, 384 kHz.
- Historical delivered artifact name: DELTA45_ROON_ALL_SAMPLE_RATES.zip (artifact is not stored in this repository by this checkpoint).

## Validation and next steps
1. Keep untouched D39 as control and D45 as promising candidate.
2. Listen across solo piano, orchestral, acoustic jazz, male/female voice, electronic, dry and reverberant productions, level-matched.
3. Measure D45 with the same verified mic/stand/orientation, calibrated L/R and L+R, and compare against D39 at octave and two-octave broad scales. Include finer inspection for narrow resonances and bass room effects.
4. Confirm usable 25–40 Hz output with distortion/headroom checks before boosting further; do not equate in-room 30 Hz SPL with unlimited clean extension.
5. If D45 survives repeat listening, use latest genuinely raw/unfiltered Mytek L/R measurements to design a deliberate broad target and rerun the full three-scale algorithm with appropriate null and temporal safeguards.
6. Avoid declaring “final” based on a single listening session or a smooth graph. Test whether different recordings become more distinctive, not uniformly pleasant.

## Change control
This checkpoint records a **single macro-voicing hypothesis**. Do not cascade additional unmeasured EQ or change regional/fine correction because D45 sounds promising. Preserve source FIRs, exact construction scripts, audit tables, and raw/processed REW files when establishing a reproducible future release.
