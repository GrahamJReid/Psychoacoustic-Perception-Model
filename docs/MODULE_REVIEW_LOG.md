# PPM Module Review Log

This file is the agenda and decision ledger for building PPM. We do not implement a module until its role, mathematics, assumptions, evidence, interfaces, and tests have been reviewed.

For every module, the review should answer the same questions:

1. **Purpose** - what problem does this module solve?
2. **Inputs** - exactly what data enters, including units, calibration frame, sample rate, channel/position identity, and metadata.
3. **Outputs** - exactly what leaves, including units and uncertainty/confidence where applicable.
4. **Mathematics** - equations and transforms, with every variable defined.
5. **Published basis** - which parts come from literature/standards and what those sources actually support.
6. **Project decisions** - which parts are PPM engineering choices rather than published constants.
7. **Alternatives considered** - plausible implementations and why one is preferred.
8. **Failure modes** - ways the module can produce a plausible-looking but wrong answer.
9. **Interaction with neighbors** - what assumptions are passed to/from adjacent modules.
10. **Acceptance tests** - synthetic and real-data tests required before integration.
11. **Diagnostics** - plots/tables/audits a human should inspect.
12. **Decision record** - final chosen implementation, unresolved questions, and date/version.

---

## Module 0 - Data model and measurement I/O

### Questions to resolve
- What is the canonical in-memory representation of one measurement?
- How do we preserve raw impulse samples, sample rate, timing reference, REW data offset, sweep level, microphone calibration metadata, source channel, microphone position, and measurement role?
- How do we distinguish absolute acoustic calibration from file-level amplitude/calibration coordinates?
- How do we prevent comparisons across measurement campaigns with incompatible playback levels or offsets?
- Should IRs be resampled on import or remain at native rate until a specific processing stage?
- How do we align impulses using acoustic timing reference without accidentally deleting real propagation delay?
- How do we record provenance and hashes so a result can always be traced to exact source files?
- What validation should reject malformed/truncated/normalized/windowed/minimum-phase inputs?
- What metadata must be mandatory versus optional?

### Mathematics/topics
- discrete-time impulse response h[n]
- sample time t=n/fs
- FFT conventions and normalization
- complex transfer H[k]
- amplitude calibration / REW offset handling
- time alignment and delay decomposition
- resampling theory if required

### Required tests
- REW text round-trip / known impulse
- sample-rate correctness
- calibration-frame invariance
- timing-reference preservation
- malformed metadata rejection

Status: **OPEN - first implementation review candidate**

---

## Module 1 - Broad acoustic-response representation

### Questions to resolve
- What exactly should “broad response” mean mathematically?
- Is the current ~70% 1/6-oct + ~30% 1/12-oct blend still the best representation?
- Should smoothing be Gaussian in log-frequency, fractional-octave integration, ERB-based, or another representation?
- How should behavior near 20 Hz and 20 kHz be handled without edge bias?
- Should smoothing width vary with frequency?
- Should the same representation be used for line placement, event detection, and correction rendering, or should those be separate?
- How do we make sure broad normalization does not chase comb filtering?
- How do we quantify the bandwidth of an event rather than relying on visual judgment?

### Mathematics/topics
- log-frequency coordinate u=log2(f)
- fractional-octave Gaussian kernels
- power-domain versus dB-domain smoothing
- robust median/quantile aggregation
- edge handling

### Required tests
- broad synthetic peak retained
- narrow comb tooth rejected
- edge-frequency stability
- amplitude invariance

Status: **OPEN**

---

## Module 2 - Acoustic reference-line solver

### Questions to resolve
- What is the principled way to choose the vertical position of the 20 Hz-20 kHz line?
- Should the current 20th-percentile plateau method survive, or should line position be solved as an optimization problem?
- Which frequencies are allowed to influence line placement?
- How do natural speaker rolloffs avoid dragging the line downward while still being evaluated against the line?
- Should line placement consider correction cost, headroom, number/size of deficits, spatial stability, or PPM downstream?
- Is a perfectly horizontal line always the physical reference, or are there circumstances where calibration/direct-field physics require a slowly varying baseline?
- How is line placement made invariant to overall playback gain?

### Candidate formulation
C* = argmin_C [E_residual(C) + lambda E_boost(C) + mu E_unsafe(C)]

The exact terms and coefficients are **not yet defined** and must not be invented without review.

### Required tests
- global gain shift leaves relative solution unchanged
- deep LF/HF rolloff does not collapse the line
- broad excess receives expected authority
- pathological null does not force line upward/downward irrationally

Status: **OPEN - high priority**

---

## Module 3 - Event detector and correction authority

### Questions to resolve
- How is a broad stable peak formally detected?
- How do repeatability and spatial stability become evidence without arbitrary psychoacoustic weights?
- Should center and spatial evidence use min(center, spatial), quantiles, confidence intervals, or a probabilistic model?
- How should independent L/R evidence interact with LR evidence?
- How do we distinguish energy deficit from destructive cancellation?
- How do event width, depth/height, phase behavior, decay, and boost requirement affect authority?
- Can authority be categorical first (correct / constrain / observe / reject) rather than a single invented scalar?
- How should uncertainty propagate to the optimizer?

### Event classes
- broad stable excess
- broad stable deficit
- narrow spatially unstable feature
- LR cancellation
- modal persistence
- reflection/comb event
- stable excess group delay
- program-dependent PPM discrepancy

### Required tests
- stable broad peak -> strong cut authority
- moving notch -> no mandatory inverse
- LR-only cancellation -> no source boost
- broad stable deficit -> limited candidate authority

Status: **OPEN - high priority**

---

## Module 4 - Stage-1 magnitude-correction generator

### Questions to resolve
- Should +1 dB above line remain a hard engineering ceiling or become a tolerance band?
- How do we generate a smooth correction from event authority without creating excessive FIR complexity?
- Should cuts be exact to the line+1 dB ceiling or softly regularized?
- What maximum cut is acceptable?
- When, if ever, are Stage-1 boosts permitted?
- How do we preserve LF extension while reducing excess?
- How do we protect natural HF behavior while still maintaining a full-band reference?
- How do L/R filters remain independent while preserving stereo image/coherence?

### Required tests
- stable excess ends <= +1 dB in modeled broad response
- no automatic boost into cancellation
- LF extension preserved
- no correction outside declared audible/processing domain

Status: **OPEN**

---

## Module 5 - Phase analysis and correction

### Questions to resolve
- What is the exact direct-arrival isolation procedure?
- How is minimum phase separated from excess phase?
- How is excess group delay computed and unwrapped robustly?
- What defines source-attributable/stable phase across repeats and offsets?
- What frequency floor is physically defensible for phase inversion in this measurement geometry?
- How do we audit pre-ringing and spatial robustness?
- How should magnitude and phase corrections be composed without double-counting?

### Non-negotiable policy
No arbitrary percentage phase correction. Observability is not correction authority.

### Required tests
- known all-pass/excess-delay synthetic case
- minimum-phase case -> no false correction
- spatially unstable phase -> rejected
- pre-ringing audit

Status: **OPEN; existing RAW5 behavior is reference evidence**

---

## Module 6 - Probe bank

### Questions to resolve
- What probes are needed to expose the perceptual mechanisms PPM claims to model?
- Which probes are tonal-estimation probes versus stress diagnostics?
- What durations, levels, modulation rates, correlation states, and spectra are justified?
- How do we freeze random seeds and waveform hashes?
- Should program-independent probes be supplemented by representative music excerpts for validation only?
- How do we prevent stress probes from dominating the tonal target?

### Current evidence
Historical bank contains correlated/decorrelated broadband modulation conditions plus transient/LF/harmonic stress probes. Exact final bank must be reviewed before being treated as canonical.

Status: **OPEN**

---

## Module 7 - Auditory front end / excitation

### Questions to resolve
- Which exact Moore-Glasberg/MGS equations are implementable from published sources?
- What internal sample rate and FFT/time-window bank are required?
- What outer/middle-ear transfer is appropriate for the intended listening condition?
- What auditory-filter/ERB grid is canonical?
- How is excitation computed and normalized?
- What parts can be tested against published examples or reference implementations?
- Where does PPM intentionally differ from an ISO-conformant loudness implementation?

### Required rule
Never label PPM ISO 532-3 conformant unless conformance has actually been established.

Status: **OPEN - research-heavy**

---

## Module 8 - Specific loudness and level calibration

### Questions to resolve
- How is excitation converted to specific loudness band-by-band?
- What absolute SPL calibration does the loudness model require?
- How do sweep level/file amplitude/room SPL map into that calibration?
- How should equivalent measured and ideal conditions be level-matched?
- How does low-frequency hearing sensitivity enter through the model without becoming a preference bass shelf?
- How do we validate calibration invariance across measurement campaigns?

Status: **OPEN - critical before trusting absolute PPM**

---

## Module 9 - Temporal model

### Questions to resolve
- Which published attack/release/time-varying loudness equations should be used?
- How do we retain frequency-specific N'(f,t) rather than summing too early?
- How are steady-state and event/tail residuals reduced into a stable PPM estimate?
- How do Fazenda modal-decay thresholds constrain validation without becoming a decay->dB formula?
- How do Lee/Cabrera reverberance findings inform validation?
- How are temporal masking and persistence represented without double counting what convolution already contains?

Status: **OPEN - research-heavy**

---

## Module 10 - Stereo/binaural handling

### Questions to resolve
- What can legitimately be inferred from separate L/R loudspeaker measurements and LR summation?
- What cannot be claimed without ear/HATS measurements?
- Should current PPM combine channel-specific perceptual estimates, LR coherence diagnostics, or a limited binaural-inspired interaction model?
- How should correlated/decorrelated probes be interpreted?
- What future measurement upgrade would enable true binaural modeling?

Status: **OPEN**

---

## Module 11 - PPM residual/reduction

### Questions to resolve
- What exactly is the frequency-resolved measured-versus-ideal quantity reported in dB?
- How do steady and transient/event conditions combine?
- Median, minimax, quantile envelope, or another robust ensemble statistic?
- How is uncertainty represented?
- What happens when ideal specific-loudness support is near zero?
- How do we prevent diagnostic probes from generating spurious tonal correction?
- What numerical tolerance defines “PPM=0” in practice?

Status: **OPEN - central theoretical module**

---

## Module 12 - Closed-loop optimizer

### Questions to resolve
- How is a PPM residual converted into a candidate acoustic actuator?
- What regularization prevents one iteration from overcorrecting?
- How are physical authority and PPM evidence combined?
- How are boosts capped/rejected?
- What objective measures improvement across frequency, probes, channels, and uncertainty?
- What is the stopping criterion?
- How do we guarantee that correction is not assumed to equal -PPM?

Status: **OPEN**

---

## Module 13 - FIR renderer and deployment

### Questions to resolve
- Canonical sample rate and FIR length?
- Frequency-grid interpolation method?
- Linear/minimum/mixed-phase construction as appropriate?
- Windowing/truncation strategy?
- Peak alignment/latency policy?
- Headroom normalization?
- Numerical precision and WAV encoding?
- Phase and magnitude verification after finite rendering?
- Roon and CamillaDSP packaging and manifests?

Status: **OPEN; existing working filters provide regression references**

---

## Module 14 - Diagnostics, reports, and reproducibility

### Questions to resolve
- What plots are mandatory for every Beta?
- Which raw/acoustic/PPM curves are allowed on one graph without confusing coordinate systems?
- How do we display confidence and correction authority?
- What manifest fully reproduces a run?
- How are source hashes, code commit SHA, parameter spec, and generated filter hashes recorded?
- How do we prevent old measurement states from being mistaken for current ones?

Status: **OPEN**

---

# Proposed review order

The implementation should not simply follow file order. Recommended discussion sequence:

1. Data model / measurement I/O
2. Broad acoustic representation
3. Acoustic reference-line solver
4. Event detector / correction authority
5. Stage-1 correction generator
6. FIR rendering fundamentals
7. Phase module
8. Level calibration
9. Probe bank
10. Auditory front end / excitation
11. Specific loudness
12. Temporal model
13. Stereo/binaural limits
14. PPM residual/reduction
15. Closed-loop optimizer
16. Diagnostics/reproducibility

This order gets the physically validated Beta-3 architecture formalized first, then builds the perceptual engine on a stable measurement and correction foundation.

# Decision discipline

When a review concludes:

- update this log with the chosen design and rejected alternatives;
- update `PPM_SPEC.yaml` if an invariant changes;
- update `PPM_STATE.md` with the current checkpoint;
- add tests before or alongside implementation;
- cite research in `docs/RESEARCH.md`;
- mark unresolved questions explicitly rather than silently filling them with guessed coefficients.
