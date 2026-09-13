# PPM Research Index

This page separates published evidence from PPM project-specific engineering decisions. A citation here supports only the claim actually established by the source; it does not automatically validate the entire PPM architecture or any exact filter coefficient.

For the current end-to-end reference architecture, read `docs/BETA12_16_REFERENCE_SYSTEM.md` first.

## Core auditory/loudness model

### Glasberg & Moore (2002)
**A model of loudness applicable to time-varying sounds.** Journal of the Audio Engineering Society, 50(5), 331-342.

Role in PPM: waveform-input time-varying loudness architecture; auditory spectral analysis, excitation, specific loudness, and temporal processing.

- AES E-Library: https://aes2.org/publications/elibrary-page/?id=11024

### ISO 532-3:2023
**Acoustics - Methods for calculating loudness - Part 3: Moore-Glasberg-Schlittenlacher method.**

Role in PPM: modern standardized context for the Moore-Glasberg-Schlittenlacher stationary/time-varying loudness family. PPM is not claimed to be a certified ISO 532-3 implementation.

- https://www.iso.org/standard/69856.html

### Moore et al. - binaural inhibition
**A loudness model for time-varying sounds incorporating binaural inhibition.** Trends in Hearing.

Role in PPM: establishes that binaural interaction can matter to loudness modeling. Current loudspeaker microphone measurements are not true ear/HATS measurements, so PPM must not overclaim binaural measurement.

- https://doi.org/10.1177/2331216516682698

## Auditory frequency selectivity

### Moore & Glasberg (1983)
Research on auditory-filter bandwidth / ERB relationships.

Role in PPM: frequency selectivity and the principle that neighboring frequencies are not perceptually independent.

## Modal decay audibility

### Fazenda, Stephenson & Goldberg (2015)
**Perceptual thresholds for the effects of room modes as a function of modal decay.** Journal of the Acoustical Society of America, 137(3), 1088-1098.

Role in PPM: frequency-dependent audibility constraint for low-frequency modal decay (32-250 Hz). The paper does **not** supply a direct decay-time-to-EQ-dB conversion.

Reported direction: decay thresholds become substantially shorter as modal frequency rises. This argues against a uniform decay penalty across the bass.

- https://doi.org/10.1121/1.4908217
- https://pubmed.ncbi.nlm.nih.gov/25786924/

## Perceived decay / reverberance and loudness

### Lee & Cabrera (2010)
**Effect of listening level and background noise on the subjective decay rate of room impulse responses: Using time-varying loudness to model reverberance.** Applied Acoustics, 71(9), 801-811.

Role in PPM: supports using time-varying loudness behavior when reasoning about perceived decay/reverberance rather than relying only on conventional EDT/RT metrics.

- https://doi.org/10.1016/j.apacoust.2010.04.005

### Lee, Cabrera & Martens (2012)
**The effect of loudness on the reverberance of music: reverberance prediction using loudness models.** JASA, 131(2), 1194-1205.

- https://doi.org/10.1121/1.3676602

## Spatial / multiple-point room equalization

### Multiple-Point Equalization in a Room Using Adaptive Digital Filters
Role in PPM: supports the general principle that spatial variation matters and single-point inversion is not sufficient evidence for correction throughout a listening region.

- https://aes.org/publications/elibrary-page/?id=6063

### Welti & Devantier (2006)
**Low-Frequency Optimization Using Multiple Subwoofers.** Journal of the Audio Engineering Society, 54(5), 347-365.

Role in PPM: spatial consistency of low-frequency response and the importance of considering multiple listening positions.

## Room equalization review

### Cecchi et al. (2018)
**Room Response Equalization-A Review.** Applied Sciences, 8(1), 16.

Role in PPM: broad technical context for room-response equalization methods, limitations, and system architectures.

- https://doi.org/10.3390/app8010016

## Mixed-phase / phase-correction architecture

### Dirac Live - A technical overview (2025)
Dirac's public technical paper describes Dirac Live as mixed-phase room correction. It states that excess phase is corrected only when common to all measurement locations, specifically to avoid objectionable pre-ringing/artifacts.

Role in PPM/BETA12.15: supports the principle that phase authority should be spatially robust and artifact constrained rather than based on a single-point wrapped-phase trace.

- https://www.dirac.com/wp-content/uploads/2025/07/Dirac-Live-Whitepaper.pdf

### US8194885B2 - Spatially robust audio precompensation
The patent describes multi-position precompensation and selective inversion of non-minimum-phase behavior only when inversion remains sufficiently safe with respect to pre-ringing.

Role in PPM/BETA12.15: supports cautious mixed-phase inversion, multi-position robustness, and regularized/safe correction rather than blanket inversion.

- https://patents.google.com/patent/US8194885B2/en

### US10284995B2 - Reducing the phase difference between audio channels at multiple spatial positions
The patent describes frequency-dependent inter-loudspeaker differential-phase (IDP) correction based on acoustic transfer functions measured at multiple spatial positions.

Role in PPM/BETA12.15: supports treating interspeaker differential phase as a legitimate separate correction layer. It does **not** imply that maximizing LR SPL is the correct objective.

- https://patents.google.com/patent/US10284995B2/en

### Trinnov Optimizer documentation
Trinnov's Optimizer documentation explicitly describes two approaches: a time-based early-reflection treatment and an energetic late-reverberation treatment. The early-reflection quantity is expressed with a frequency-dependent cycle-based time-frequency window.

Role in PPM/BETA12.15: supports classifying direct/early/late acoustic behavior before correction and avoiding the assumption that every phase/reflection feature should be inverted as one monolithic transfer function.

- https://www.trinnov.com/site/assets/files/2135/mc-pro_manual_v3_8.pdf

## Loudspeaker capability / ATC-specific evidence

### ATC SCM20ASL/ASLT manual
Current family documentation specifies a low-frequency cutoff around 55 Hz (-6 dB, anechoic) and a 2.2 kHz crossover for the current SCM20ASL/ASLT implementation.

Role in BETA12.16: loudspeaker capability evidence. This supports caution against deep manufactured LF extension, but it does **not** require an in-room response to imitate the anechoic rolloff.

- https://atc.audio/wp-content/uploads/2025/04/ATC_SCM20_manual.pdf

### ATC SCM20ASL Pro manual - LF shelf caution
ATC documentation warns that low-frequency shelf boost is obtained at the expense of transient accuracy, headroom, and distortion performance.

Role in BETA12.16: supports the conservative no-manufactured-extension policy below the speaker's comfortable region.

- https://atc.audio/wp-content/uploads/2022/10/ATC-SCM20ASL-PRO-MANUAL-121022-web-4.pdf

### ATC SCS70 Pro manual - SCM20 initial subwoofer setting
ATC recommends 65 Hz as the **initial** frequency setting for SCS70 Pro used with SCM20ASL Pro.

Role in planned future 2.2 branch: manufacturer-supported starting point for mains/sub integration. It is not treated as an immutable crossover law and is not a rule for the current ATC-only BETA12.16 filter.

- https://atc.audio/wp-content/uploads/2022/07/ATC_SCS70_Pro_Manual_6-5-22.pdf

## Project-specific decisions (not literature constants)

The following are current PPM engineering choices and must not be misrepresented as universal psychoacoustic laws:

- `PPM(f)=0` as the project's operational neutrality criterion;
- one horizontal 20 Hz-20 kHz acoustic zero;
- approximately +1 dB maximum broad trustworthy excess above the line as an engineering tolerance;
- robust central-plateau line-height derivation;
- approximately 70/30 one-sixth/one-twelfth-octave broad-response blend;
- exact event/correction-authority logic;
- conservative boost policy;
- the BETA12.16 `harvest natural extension` LF rule;
- BETA12.16 transition bands (12-20 fade-in, 20-60 LF authority, 60-75 return, >=75 parent exact);
- the exact BETA12.15 phase coefficients and gates;
- BETA12.16 as the current ATC-only listening/regression reference.

## Current methodology documents

- `docs/BETA12_16_REFERENCE_SYSTEM.md` - definitive current end-to-end reference system and do/don't rules.
- `docs/ARCHITECTURE.md` - compact architecture and decision boundaries.
- `PPM_SPEC.yaml` - machine-readable current design invariants.
- `PPM_STATE.md` - current authoritative checkpoint and reference filter.
