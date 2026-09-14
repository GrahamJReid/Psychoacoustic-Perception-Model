# LR Physical-Line Magnitude Objective

**Date:** 2026-09-14  
**Status:** Normative methodology clarification  
**Scope:** Stereo magnitude correction / physical-line stage

This document clarifies and supersedes any earlier wording that treats the physical line as an independent left-channel target and independent right-channel target.

## Governing rule

The **physical line belongs to the summed stereo acoustic response, LR**.

The magnitude objective is:

`LR_acoustic(f) -> physical_line(f)`

unless measurement evidence shows that a departure is not safely or physically correctable. In that case the departure must be investigated and explicitly classified rather than silently forcing it to the line.

Left and right are **independent actuators serving the LR objective**. They are not independent targets that must each sit on the physical line.

Therefore:

- do not ask whether L individually is on the physical line as a success criterion;
- do not ask whether R individually is on the physical line as a success criterion;
- do ask whether the resulting **complex LR sum** is on the physical line;
- use separate L/R measurements to determine how attenuation or other justified magnitude authority should be distributed between channels;
- preserve L/R independence so one channel can receive more or less magnitude correction when that is the cleanest way to produce the correct LR result;
- never apply a shared L/R correction merely because it is convenient when independent actuation is required.

A common-mode L/R magnitude move is valid when it is the cleanest solution because multiplying both channels by the same positive-real gain moves LR by the same gain without changing relative L/R balance or phase. Independent allocation is used when channel-specific evidence makes it preferable.

## The physical line

The physical line is one horizontal acoustic reference extending through the useful full band. Its height is established from a robust, reliable stereo central-band plateau and then extended horizontally.

The line is the **magnitude goal**, not merely a decorative reference and not merely a ceiling, except where physical/correction authority is explicitly withheld.

When LR is above the line, remove the supported excess.

When LR is below the line, investigate why before applying boost. Relevant questions include:

- Is the deficit caused by L/R cancellation or poor summation efficiency?
- Is it a narrow or spatially unstable room null?
- Is it below the loudspeaker's safe extension capability?
- Is it broad and repeatable across measurements?
- Is the L/R complex relationship stable enough for correction?
- Can the deficit be corrected without unacceptable headroom, excursion, distortion, or temporal artifacts?

If the deficit is a cancellation, unstable null, or loudspeaker-limit problem, **do not force it to the line**. If it is broad, repeatable, physically supported, and safely correctable, magnitude authority may be granted to move LR toward the line.

## Low-frequency rule

The same LR-first rule applies in the low end.

The true Aug. 7 raw measurements showed the stereo LR response approximately:

| Hz | Raw LR vs physical line |
|---:|---:|
| 20 | -9.76 dB |
| 25 | -5.85 dB |
| 30 | -3.72 dB |
| 35 | -0.69 dB |
| 40 | +3.55 dB |
| 45 | +4.27 dB |
| 50 | +3.26 dB |
| 52 | +1.48 dB |
| 55 | -1.55 dB |
| 60 | -5.41 dB |

Correct interpretation:

- 20-35 Hz: the stereo system is naturally rolling off. Do not manufacture extension without separate capability evidence.
- 40-52 Hz: the **stereo system itself has real room-supported excess above the LR physical line**. Preserve the extension but attenuate the summed LR excess toward the line.
- 55-60 Hz and the broader nearby cancellation region: LR falls below the line because of stereo/room interaction; do not blindly boost it to the line.

The individual L and R values at 40-52 Hz are useful for deciding how to distribute attenuation, but neither individual channel is required to equal the physical line.

## Phase is a separate objective

LR-first magnitude optimization must **not** be confused with maximizing LR level through phase rotation.

Phase/timing correction remains independently justified from physical, excess-phase, spatial-coherence, direct/early/late, and artifact evidence. LR is used to validate phase behavior, but increased LR SPL alone is not a valid phase objective.

Thus the architecture is:

`TRUE RAW L/R + LR -> LR PHYSICAL LINE -> INDEPENDENT L/R MAGNITUDE ACTUATION SERVING LR -> PPM / PERCEPTUAL VALIDATION -> INDEPENDENTLY JUSTIFIED PHASE/TIMING -> REMEASURE LR -> VERIFY`

The ordering in an implementation may be iterative because magnitude and phase interact in the complex stereo sum, but the objectives remain distinct.

## Acceptance criterion

A magnitude candidate is accepted only after remeasurement shows that:

1. broad LR magnitude approaches the physical line where correction authority exists;
2. departures left below the line have an explicit physical reason for being left unfilled;
3. L/R actuation has not damaged stereo balance, timing, or coherence;
4. no channel has been forced to an independent target merely to make its individual plot look flat;
5. subjective listening is used as validation for artifacts or model failure, not as a hand-drawn target curve.

## Supersession note

Where `docs/BETA12_16_REFERENCE_SYSTEM.md` says that L/R magnitude are independently derived relative to the physical line and LR is only validation, interpret that as historical BETA12.16 construction logic. For all new magnitude work, this document is authoritative: **the physical line is the LR magnitude objective; L and R are independent actuators that serve that summed result.**
