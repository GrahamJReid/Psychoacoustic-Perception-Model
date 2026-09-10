# PPM Research Index

This page separates published evidence from PPM project-specific engineering decisions. A citation here supports only the claim actually established by the source; it does not automatically validate the entire PPM architecture.

## Core auditory/loudness model

### Glasberg & Moore (2002)
**A model of loudness applicable to time-varying sounds.** Journal of the Audio Engineering Society, 50(5), 331-342.

Role in PPM: waveform-input time-varying loudness architecture; auditory spectral analysis, excitation, specific loudness, and temporal processing.

- AES E-Library search: https://aes2.org/publications/elibrary-page/?id=11024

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

## Project-specific decisions (not literature constants)

The following are current PPM engineering choices and must not be misrepresented as universal psychoacoustic laws:

- `PPM(f)=0` as the project's operational neutrality criterion;
- one horizontal 20 Hz-20 kHz acoustic zero;
- approximately +1 dB maximum broad trustworthy excess above the line;
- 20th-percentile line-height placement used in the current Beta implementation;
- approximately 70/30 one-sixth/one-twelfth-octave broad-response blend;
- exact event/correction-authority logic;
- conservative boost policy;
- Beta 3 as the current listening/regression reference.

## Definitive methodology document

The long-form research/methodology DOCX should be stored in this repository under `docs/` and linked here once uploaded. It is the human-readable companion to `PPM_SPEC.yaml`, while the repository source and tests remain the executable source of truth.
