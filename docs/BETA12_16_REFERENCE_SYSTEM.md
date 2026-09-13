# BETA12.16 Reference Correction System

**Date:** 2026-09-13  
**Status:** Current best ATC-only listening/reference filter  
**Filter:** `BETA12.16_RAW_LF_CEILING_20_60`  
**Parent:** `BETA12.15_DIRAC_TRINNOV_PHASE_RECONSTRUCTION`

This document freezes the complete reasoning architecture that produced the current BETA12.16 reference. It is intentionally more important than any single coefficient table: future work should be able to reproduce the *decision system* without reconstructing it from chat history.

The current system is:

`TRUE RAW IR -> PHYSICAL LINE -> PHYSICAL CORRECTION AUTHORITY -> PPM -> COMMERCIAL-STYLE PHASE LAYERS -> ATC-INFORMED LF EXTENSION CEILING -> FIR -> REMEASURE -> VERIFY`

The stages are related but not interchangeable. Magnitude, phase, decay, spatial behavior, stereo summation, and psychoacoustic modeling are evidence/actuators; none of them independently defines neutrality.

---

## 1. Governing objective

The final perceptual objective remains:

`PPM(f) = 0 dB`

PPM zero is not a house curve and is not moved to accommodate preference comments.

Before PPM is allowed to act, the system establishes a physically coherent acoustic reference. That reference is a horizontal full-band acoustic zero extending from 20 Hz to 20 kHz. The existence of the line does **not** imply that every deficit must be boosted to it.

The practical hierarchy is:

1. **Physical loudspeaker/room system** — what acoustic output and timing the real system produces.
2. **Physical line / correction authority** — remove trustworthy excess; do not blindly fill cancellations or exceed loudspeaker capability.
3. **PPM** — evaluate the perceptual residual of the physically normalized measured system.
4. **Phase correction** — apply only when supported by robust physical/spatial evidence; preserve magnitude unless a separate magnitude stage is explicitly run.
5. **Closed-loop validation** — remeasure and verify the actual acoustic result.

Listening is a validation signal, not an instruction to hand-shape a target.

---

## 2. Measurement source hierarchy

### 2.1 Primary source data

New FIR magnitude decisions require **separate left and right measurements**. Left and right are two acoustic systems and are solved independently.

For the current ATC/Mytek raw campaign, the authoritative raw set is the Aug. 7, 2026 acoustic-timing-reference set:

- L center A/B/C
- R center A/B/C
- L spatial offsets: left, right, forward, up
- R spatial offsets: left, right, forward, up
- LR center A/B/C as stereo/summation validation

The repository raw-reference manifest is the file identity authority.

### 2.2 LR role

LR is required evidence, but it is **not** a substitute for separate-channel derivation.

Use LR to answer:

- Does independently derived L/R correction sum sensibly?
- Is a feature primarily an interspeaker cancellation?
- Does natural low-frequency room support survive in stereo?
- Does a proposed phase change improve or damage stereo coherence?

Do **not** derive a common L/R spectral correction merely because LR has a peak or null.

### 2.3 Measurement processing rules

- Preserve the full impulse response.
- Do not normalize each file independently in a way that changes the acoustic reference.
- Use the known calibration/sweep metadata.
- Broad-response analysis may smooth comb teeth, but must not erase genuine wide features.
- Current broad representation for the physical-line stage is approximately:

`S ~= 0.70 * S_1/6oct + 0.30 * S_1/12oct`

with smoothing performed in a physically consistent power-domain implementation.

---

## 3. Physical line philosophy

### 3.1 One full-band line

A single horizontal physical line extends through 20 Hz-20 kHz.

The line height must come from a robust central-band plateau where the loudspeaker/room has reliable support. Do **not** anchor the line to a locally compromised region simply because it is convenient.

BETA12.16 specifically corrects an earlier mistake in the LF work: 78-82 Hz was used as an LF normalization anchor even though that region is itself affected by room/stereo interaction. For BETA12.16 the raw measurements are referenced to a robust central plateau (implemented over the broad 300 Hz-10 kHz region) and that line is then extended horizontally into the LF.

### 3.2 Excess policy

Broad, repeatable, spatially supported acoustic excess receives strong attenuation authority.

Conceptually:

`cut(f) <= 0 dB`

and a trustworthy broad excess is driven toward the physical line (the project historically used approximately +1 dB as a tolerant ceiling rather than a universal psychoacoustic constant).

### 3.3 Deficit policy

A deficit does not automatically receive inverse gain.

Ask:

- Is it broad and repeatable?
- Does it survive nearby spatial offsets?
- Is it present in the individual channel, or only in LR?
- Is it cancellation dominated?
- How much boost would be required?
- Is it inside the loudspeaker's comfortable operating range?
- Is sufficient headroom available?
- Does the corrected system actually need the boost after PPM evaluation?

Deep/narrow/spatially unstable nulls and LR-only cancellations default to **no boost**.

---

## 4. ATC-informed low-frequency extension philosophy

This is the key BETA12.16 addition.

### 4.1 The rule

Below the loudspeaker's reliable LF region, the physical line remains the reference, but it becomes a **ceiling rather than a mandatory target**.

The desired behavior is:

`acoustic_result(f) <= physical_line(f)`

with no requirement to force a natural deficit upward.

More plainly:

- natural raw output **above** the line -> cut toward the line;
- natural raw output **on** the line -> leave it;
- natural raw output **below** the line -> preserve the deficit unless a separate, explicitly justified boost stage earns authority;
- never impose a high-pass or synthetic rolloff merely because the anechoic specification rolls off;
- never manufacture extension simply to make a graph flat.

This is the project's **harvest natural extension** rule.

### 4.2 Why this is ATC-informed rather than ATC-dictated

ATC specifies the SCM20ASL/ASLT low-frequency cutoff at approximately 55 Hz (-6 dB, anechoic/free-standing depending document/version) and warns that LF shelf boost trades against transient accuracy, headroom, and distortion. Those specifications are important capability evidence, but they do **not** mean an in-room response must be forced to follow the anechoic rolloff.

If the room naturally supports useful response below 55 Hz without electrical boost, that acoustic output is real and should be preserved up to the physical line.

The current ATC-only LF rule is therefore more precise than either extreme:

- **wrong extreme A:** force the SCM20 flat to 20 Hz with boost;
- **wrong extreme B:** force the in-room system to imitate the 55 Hz anechoic rolloff.

The correct current rule is: **use whatever real extension the loudspeaker/room already provides, cut excess, do not manufacture deficits.**

### 4.3 BETA12.16 raw evidence

Using the true Aug. 7 raw measurements referenced to the full-band physical line, the broad consensus showed approximately:

| Hz | Raw L vs line | Raw R vs line | Raw LR vs line |
|---:|---:|---:|---:|
| 20 | -12.41 dB | -9.13 dB | -9.76 dB |
| 25 | -10.54 | -5.92 | -5.85 |
| 30 | -8.14 | -3.98 | -3.72 |
| 35 | -4.29 | -1.65 | -0.69 |
| 40 | -0.76 | +3.03 | +3.55 |
| 45 | -1.63 | +4.51 | +4.27 |
| 50 | -2.02 | +3.30 | +3.26 |
| 52 | -3.64 | +1.78 | +1.48 |
| 55 | -6.42 | -0.17 | -1.55 |
| 60 | -6.65 | -1.67 | -5.41 |

Interpretation:

- 20-35 Hz is natural rolloff: preserve it; do not add boost and do not impose extra attenuation.
- 40-52 Hz contains genuine room-supported output/excess, especially in R: cut the supported excess independently.
- 55-60 Hz returns to deficit/cancellation-like behavior: do not fill it simply because the physical line exists.
- LR confirms that useful stereo extension exists around 40-50 Hz, but L/R remain independently derived.

### 4.4 BETA12.16 transition bands

Current implementation:

- 12-20 Hz: smooth fade into the raw LF-ceiling rule;
- 20-60 Hz: full raw LF-ceiling authority;
- 60-75 Hz: smooth transition back to BETA12.15 magnitude;
- >=75 Hz: BETA12.15 magnitude target unchanged.

This transition is an implementation detail of BETA12.16, not a universal crossover frequency.

---

## 5. PPM stage

PPM remains the perceptual finishing framework, not a replacement for physics.

### 5.1 Definition

`PPM(f) = P[h_measured, level] - P[h_ideal, level]`

Target:

`PPM(f) = 0 dB`

The measured impulse response is the primary object. Magnitude, reflections, decay, phase, and temporal persistence influence the signal before perceptual reduction. Do not attach arbitrary dB penalties to decay time or phase merely because a plot looks undesirable.

### 5.2 Auditory ingredients

The current architecture draws on the Moore/Glasberg family of auditory modeling concepts:

- frequency-dependent auditory filtering / ERB structure;
- excitation pattern;
- specific loudness;
- level dependence;
- temporal integration;
- masking within the auditory processing path.

PPM is not claimed to be an ISO-certified implementation.

### 5.3 PPM do/don't rules

**Do**

- compute PPM from actual measured corrected IRs;
- retain frequency-resolved output;
- use the same intended listening condition for measured and ideal comparator;
- rerender candidate corrections and recompute PPM;
- require physical correction authority before acting on a PPM deficit.

**Do not**

- redefine zero as a house curve;
- convert listening adjectives into target coefficients;
- convert decay directly into made-up EQ dB;
- assume `-PPM` is automatically the FIR gain curve;
- use PPM to justify impossible LF extension.

---

## 6. Phase architecture inherited by BETA12.16

BETA12.16 intentionally makes **no new phase optimization**. It inherits the BETA12.15 phase solution.

This is critical because BETA12.15 was the first phase pass in this lineage that subjectively retained/improved separation and sharpness without the over-coupled character of the earlier aggressive LF phase work.

### 6.1 Lessons from rejected phase approaches

**BETA12.5:** large L/R differential rotations maximized/strongly improved LR cooperation in the bass, but the authority was too aggressive. Better LR magnitude summation is not sufficient evidence that a stereo phase correction is correct.

**BETA12.10:** small differential LF rotations were safer, but the method still leaned too strongly on short-window LR cooperation. A 3- or 5-cycle window at LF includes substantial room behavior; it is not automatically a clean direct-sound phase estimate.

**BETA12.13:** removing the added LF differential phase while keeping magnitude fixed improved perceived separation/sharpness. This was decisive evidence that phase correction must not be justified by LR level recovery alone.

### 6.2 Current BETA12.15 phase model

BETA12.15 combines two bounded phase layers:

1. **Independent L/R direct/excess-phase layer** — small, coherence-gated, physics-based correction primarily in the better-observed mid/high region.
2. **Measured commercial-style interspeaker differential-phase layer** — derived from the user's actual Dirac ATC-only measurement behavior across positions and constrained by multi-position coherence/authority.

The second layer is not a claim to reproduce proprietary Dirac code. It reconstructs a public-evidence-compatible behavior: frequency-dependent interspeaker phase adjustment across multiple positions, with bounded authority and without using LR SPL as the optimization target.

### 6.3 Commercial-system evidence informing the phase design

Dirac's public technical overview describes mixed-phase correction and states that excess phase is corrected only when it is common across measurement locations, specifically to reduce the risk of pre-ringing/artifacts.

Dirac-associated patent literature describes:

- spatially robust mixed-phase precompensation in which only safely invertible non-minimum-phase behavior is corrected;
- multi-position inter-loudspeaker differential-phase (IDP) reduction using frequency-dependent phase filters for two reproduction channels.

Trinnov publicly documents a time-domain/energy-domain split in Optimizer behavior, including a time-frequency early-reflection treatment and a separate energetic late-reverberation treatment. This supports the architectural principle that direct/early/late behavior should be classified rather than blindly inverted as one response.

### 6.4 Phase do/don't rules

**Do**

- derive L/R independently;
- use multiple positions to determine whether phase behavior is robust;
- distinguish per-speaker excess phase from room-created interspeaker interaction;
- constrain pre-response/pre-ringing and group-delay behavior;
- preserve common timing unless the timing stage explicitly changes it;
- use LR as validation/coherence evidence.

**Do not**

- use arbitrary percentages of phase correction;
- flatten wrapped phase visually;
- maximize LR SPL as the phase objective;
- copy one channel's phase correction to the other;
- assume low-frequency phase is forbidden; instead require stronger evidence where direct/room separation is difficult;
- assume short-window LF phase is direct-sound phase.

### 6.5 BETA12.16 phase verification

BETA12.16 retains BETA12.15 spectral phase to numerical precision:

- max phase error vs BETA12.15, 20 Hz-20 kHz, L: approximately `1.27e-05 deg`
- max phase error vs BETA12.15, 20 Hz-20 kHz, R: approximately `7.95e-06 deg`

So BETA12.16 is a low-frequency **magnitude architecture** change, not a phase redesign.

---

## 7. BETA12.16 exact construction intent

Parent: `BETA12.15_DIRAC_TRINNOV_PHASE_RECONSTRUCTION`

Magnitude intent:

- rebuild only the very-low-frequency magnitude logic from the true raw measurement set;
- remove inherited artificial deep-LF attenuation where the raw system itself is simply rolling off;
- apply cut-only correction to genuine stable LF excess;
- preserve deficits/cancellations rather than boosting them;
- rejoin BETA12.15 smoothly by 75 Hz;
- keep the rest of BETA12.15 unchanged.

Predicted median LR result vs the full-band physical line:

| Hz | BETA12.15 LR | BETA12.16 LR |
|---:|---:|---:|
| 20 | -21.46 dB | -10.13 dB |
| 25 | -12.88 | -6.54 |
| 30 | -9.05 | -4.68 |
| 35 | -6.06 | -1.56 |
| 40 | -2.91 | +1.16 |
| 45 | -0.68 | +0.91 |
| 50 | +0.35 | +0.67 |
| 55 | -4.61 | -2.92 |
| 60 | -8.07 | -7.10 |

Important interpretation: the large positive change below ~35 Hz versus BETA12.15 is **not an attempt to boost the raw speaker flat**. It is mostly the removal of attenuation that BETA12.15 inherited. The raw SCM20/room rolloff remains.

---

## 8. Rendering / deployment invariants

For the current Mytek/CamillaDSP music path preserve the proven device schema:

- sample rate: 96 kHz
- chunk size: 2048
- `enable_rate_adjust: true`
- `target_level: 2048`
- `adjust_period: 10`
- capture device: `BlackHole 16ch`, 2 channels
- playback device: `Mytek Brooklyn DAC`, 2 channels
- do **not** force a `format:` field on either CoreAudio device
- stereo mixer: -3 dB per channel

Version labels belong at the beginning of all generated filenames.

A new FIR must be rendered from separate L/R source data unless a common-mode LR-only diagnostic is explicitly declared.

---

## 9. Acceptance gates for a successor to BETA12.16

BETA12.16 is now the ATC-only benchmark. A future candidate does not replace it merely because it is newer or visually flatter.

A successor should pass all applicable gates:

1. **Magnitude integrity** — any phase-only pass preserves intended magnitude numerically; any magnitude pass changes only authorized regions.
2. **Phase integrity** — no unintended common delay/phase changes; pre-response/pre-ringing does not materially worsen.
3. **Independent-channel integrity** — L/R remain independently derived.
4. **Spatial robustness** — corrected events remain defensible across the measurement cloud.
5. **Stereo constraint** — LR does not reveal a newly created cancellation or over-coupling problem.
6. **PPM evidence** — when a fresh PPM pass is claimed, it must use fresh measured IRs and demonstrate movement toward zero.
7. **Headroom / loudspeaker safety** — no hidden extreme boost, especially below the speaker's reliable LF region.
8. **Listening validation** — familiar material must not show new blur, hardness, image collapse, artificial clamping, or loss of natural scale.

Listening may veto a candidate and trigger investigation; it does not redefine the target.

---

## 10. Current listening status

BETA12.15 was judged the best ATC-only filter before the LF rebuild, particularly for separation, sharpness, center/depth behavior, and phase character.

BETA12.16 preserved that phase character while releasing the artificial low-end clamping. Immediate listening feedback described it as opening up and sounding less artificially clamped, followed by the assessment that it is probably the best filter produced so far.

This is post-hoc validation only. It does not become a coefficient rule.

Current reference policy:

- `BETA12.16_RAW_LF_CEILING_20_60` = current best overall ATC-only reference.
- `BETA12.15_DIRAC_TRINNOV_PHASE_RECONSTRUCTION` = phase/control parent.
- future experiments branch from or compare against BETA12.16; they do not silently overwrite it.

---

## 11. Separate future 2.2/subwoofer branch

The current BETA12.16 reference is **ATC-only**.

A future music 2.2 experiment may use two subwoofers and Dirac for crossover/time-domain integration, but that is a separate physical substrate and must not retroactively redefine the ATC-only reference.

ATC's SCS70 Pro documentation gives 65 Hz as the recommended **initial** setting when pairing an SCS70 with SCM20ASL Pro. That is a strong starting point, not a universal immutable crossover.

Proposed 2.2 workflow:

1. Preserve BETA12.16 as the control.
2. Establish the real mains/sub crossover and level/delay structure around the ATC-recommended starting point.
3. Use a suitably wide spatial measurement cloud for Dirac integration.
4. Measure the corrected 2.2 system.
5. Treat that measured system as the new physical substrate.
6. Reapply physical line + correction authority + PPM, with the key difference that the subs provide *real* acoustic bandwidth below the SCM20 range.
7. Compare final 2.2 directly against BETA12.16 before declaring a new reference.

---

## 12. Full do / don't summary

### Measurement
**Do:** separate L/R repeats; nearby spatial offsets; LR validation; acoustic timing reference; preserve IR.  
**Don't:** derive a new stereo FIR from LR alone; infer channel identity from ambiguous filenames; normalize away meaningful broadband relationships.

### Physical line
**Do:** derive line height from a robust central plateau; extend the same line through 20 Hz-20 kHz; cut supported excess.  
**Don't:** anchor the line to a local null; lower the line because the speaker rolls off; invent a bass shelf.

### LF extension
**Do:** harvest natural room-supported extension; cut excess; leave natural deficits alone below the comfort zone.  
**Don't:** force flatness to 20 Hz; impose the anechoic rolloff on the room; boost cancellation holes; add a high-pass merely for visual neatness.

### PPM
**Do:** treat `PPM=0` as the perceptual objective; use fresh measured corrected IRs; rerender and recompute.  
**Don't:** hand-voice zero; treat residual as automatic inverse EQ; convert subjective adjectives into target curves.

### Phase
**Do:** correct robust attributable phase; use multi-position evidence; constrain artifacts; preserve L/R independence.  
**Don't:** maximize LR level; flatten phase visually; use arbitrary correction percentages; copy phase from one channel to the other.

### Validation
**Do:** remeasure; compare against the reference; audit magnitude/phase/headroom; listen on varied material.  
**Don't:** accept a filter because the predicted inverse curve looks right; replace the reference on novelty alone.

---

## 13. Reproduction pseudocode

```text
load true raw L/R center repeats
load true raw L/R spatial offsets
load LR center repeats for stereo constraint

for each L and R independently:
    compute complex transfer functions
    derive robust broad response
    derive full-band physical line from reliable central plateau
    extend line horizontally to 20 Hz-20 kHz
    classify excess / deficit / cancellation / bandwidth-limited regions
    apply strong cut authority to broad stable excess
    withhold automatic boost from deficits/nulls

render physical-normalization candidate
remeasure candidate

compute PPM from measured corrected IR vs ideal comparator
propose only physically admissible PPM residual corrections
rerender + remeasure + recompute PPM

phase stage:
    estimate robust per-speaker excess phase where observable
    estimate spatially robust interspeaker differential phase separately
    constrain correction authority / pre-response / group delay
    never use LR SPL maximization as objective

LF extension stage for SCM20 ATC-only branch:
    below reliable LF region:
        if raw output > physical line: cut toward line
        else: do not boost to line
    preserve naturally available room-supported extension
    smoothly rejoin established parent response

verify:
    intended magnitude only
    intended phase only
    L/R independence
    spatial robustness
    LR stereo constraint
    headroom
    listening validation
```

---

## 14. External resources and what they support

### ATC SCM20 documentation

- ATC SCM20ASL/ASLT manual: https://atc.audio/wp-content/uploads/2025/04/ATC_SCM20_manual.pdf
- ATC SCM20ASL Pro product/specification page: https://atc.audio/professional/loudspeakers/scm20asl-pro/

Supports: speaker bandwidth/capability context; approximately 55 Hz LF cutoff (-6 dB) and current 2.2 kHz crossover information. It does **not** say an in-room response must be forced to follow an anechoic rolloff.

### ATC LF boost caution

- SCM20ASL Pro manual (legacy/current family documentation): https://atc.audio/wp-content/uploads/2022/10/ATC-SCM20ASL-PRO-MANUAL-121022-web-4.pdf

Supports: ATC's warning that LF shelf boost trades against transient reproduction, headroom, and distortion; relevant to the no-manufactured-extension policy.

### ATC SCS70 Pro / 65 Hz initial pairing reference

- SCS70 Pro manual: https://atc.audio/wp-content/uploads/2022/07/ATC_SCS70_Pro_Manual_6-5-22.pdf

Supports: 65 Hz as ATC's recommended **initial** frequency setting for SCM20ASL Pro + SCS70 Pro; useful for the future 2.2 branch, not a hard law for the ATC-only filter.

### Dirac mixed-phase / spatial robustness

- Dirac Live technical overview: https://www.dirac.com/wp-content/uploads/2025/07/Dirac-Live-Whitepaper.pdf

Supports: mixed-phase correction; excess phase correction only when common across measurement locations; artifact/pre-ringing caution.

- US8194885B2, *Spatially robust audio precompensation*: https://patents.google.com/patent/US8194885B2/en

Supports: multi-position robust mixed-phase precompensation and selective inversion of safely correctable non-minimum-phase behavior.

- US10284995B2, *Reducing the phase difference between audio channels at multiple spatial positions*: https://patents.google.com/patent/US10284995B2/en

Supports: frequency-dependent inter-loudspeaker differential-phase correction based on transfer functions at multiple spatial positions.

These resources support the *architecture*, not the exact BETA12.15 coefficients.

### Trinnov Optimizer

- Trinnov Optimizer / MC-Pro user guide: https://www.trinnov.com/site/assets/files/2135/mc-pro_manual_v3_8.pdf

Supports: explicit separation between time-based early-reflection optimization and energetic late-reverberation treatment; default early-reflection window described in cycles. This supports classifying temporal behavior before correction rather than treating all phase/reflection behavior as one invertible transfer function.

### Auditory / PPM foundation

See `docs/RESEARCH.md` for the maintained research index covering Moore/Glasberg auditory modeling, ISO 532-3 context, modal-decay audibility, reverberance/loudness, multi-point equalization, and room-equalization review literature.

---

## 15. Artifact identity

Current generated packages from the 2026-09-13 BETA12.16 build:

- `BETA12.16_RAW_LF_CEILING_20_60_CAMILLA.zip`
  - SHA-256: `6c086c9c6fa142fd25652694b4633721aeb751840e5585b0151e6a65fed9e6dc`
- `BETA12.16_RAW_LF_CEILING_20_60_ROON.zip`
  - SHA-256: `32e5de399b90bd13d2ed8a336070904252bd508342cfbdaac3cdd61360a1079b`

The Camilla package contains the audit CSV, method note, verification JSON, config, README, and stereo FIR WAV. The Roon package contains the equivalent filter/audit materials without the Camilla configuration.

---

## 16. Rule for future development

Do not reconstruct this system from conversational memory.

Read, in order:

1. `PPM_STATE.md`
2. `PPM_SPEC.yaml`
3. this document
4. `docs/ARCHITECTURE.md`
5. `docs/RESEARCH.md`
6. current source/tests
7. raw measurement manifest and relevant frozen measurement artifacts

If a future result conflicts with this reference, preserve BETA12.16 and branch the experiment. Change the architecture only when the measurements, closed-loop results, or credible external evidence justify the change.
