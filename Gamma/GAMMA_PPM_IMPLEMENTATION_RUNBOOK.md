# Gamma PPM Implementation and Runbook

Status: FROZEN IMPLEMENTATION PLAN — architecture/mathematics frozen; numerical hyperparameters require synthetic validation before room authority
Date: 2026-09-20
Companion: Gamma/GAMMA_PPM_MATHEMATICAL_DESIGN_PROPOSED.md

## 0. Meaning of "frozen"

The Gamma PPM architecture is frozen for implementation.

Do not redesign the perceptual objective from listening impressions or room results. If implementation or synthetic validation falsifies an assumption, document the failing test and revise the design explicitly.

Not yet numerically frozen:
- epsilon_k values / near-threshold stabilizer;
- robust-loss transition;
- exact deterministic probe durations/seeds;
- optimizer control-point spacing;
- regularization coefficients;
- hard gain/headroom limits;
- experimental stopping tolerance;
- final common makeup-gain formula.

These values are outputs of the validation procedure below, not knobs to tune on the room.

## 1. Non-negotiable Gamma order

RAW
-> PHYSICAL LR MAGNITUDE OBJECTIVE
-> INDEPENDENT L/R MAGNITUDE ACTUATION
-> CLOSED-LOOP REMEASUREMENT
-> FREEZE MAGNITUDE
-> FRESH PPM BASELINE MEASUREMENT
-> PPM OPTIMIZATION
-> CLOSED-LOOP PPM REMEASUREMENT
-> FREEZE PPM
-> COMMON MAKEUP GAIN
-> FINAL MAGNITUDE/PPM VERIFICATION

Generalized phase correction is NOT part of this sequence. Any phase experiment begins only after accepted magnitude+PPM and has separate authority/tests.

For Gamma, this sequence supersedes any older Beta-era sequence in PPM_SPEC.yaml that places phase inside the magnitude/PPM optimizer.

## 2. Mathematical objects

For deterministic probe x_q[n], measured acoustic IR h_s[n], ideal comparator h_i[n], and scalar pressure calibration K:

y_m,q[n] = K * (x_q * h_s)[n]
y_i,q[n] = K * (x_q * h_i)[n]

Pass both through the same Moore/Glasberg/Schlittenlacher-compatible monaural auditory front end F:

M_q[k,n] = F(y_m,q)[k,n]
I_q[k,n] = F(y_i,q)[k,n]

where k is the 0.25-Cam auditory-frequency index and n is the 1-ms auditory-model time index.

Primary residual:

R_q[k,n] = (M_q[k,n] - I_q[k,n]) /
           (M_q[k,n] + I_q[k,n] + epsilon_k)

Required diagnostics:
D_q[k,n] = M_q[k,n] - I_q[k,n]
L_q[k,n] = log((M_q[k,n] + epsilon_k)/(I_q[k,n] + epsilon_k))

R is the optimization residual. D and L are diagnostics only.

Audibility weight:

A_q[k,n] = W(max(M_q[k,n], I_q[k,n]), T_k)

where T_k is the model-derived near-threshold specific-loudness reference and W is a frozen monotonic weighting function selected before room use.

Per-probe loss:

J_q = sum_{k,n} A_q[k,n] * rho(R_q[k,n]) /
      sum_{k,n} A_q[k,n]

rho is a smooth robust loss. Initial implementation should expose pseudo-Huber/Huber candidates, but the chosen form and transition are frozen by synthetic tests, not listening.

Probe-class loss:

J_class = median_q(J_q) for repeated realizations in that class.

Primary aggregate:

J_percept = mean_c(J_class,c)

Also report:

J_worst = max_c(J_class,c)

and event-window losses for ACTIVE, EARLY_DECAY, LATE_TAIL.

Do not sum over Cam or time before forming R.

## 3. Candidate L/R correction mathematics

Independent magnitude actuators:

C_L(f; theta_L)
C_R(f; theta_R)

Candidate complex acoustic responses:

H_L,c(f) = H_L,m(f) C_L(f)
H_R,c(f) = H_R,m(f) C_R(f)

Predicted stereo:

H_LR,c(f) = H_L,c(f) + H_R,c(f)

C_L and C_R are magnitude-only Gamma actuators. They may be represented as smooth log-magnitude/ERB control functions and rendered into realizable FIRs without introducing a generalized phase objective.

Never set C_L = C_R merely for convenience.

Optimization:

min_{theta_L,theta_R}
J_total =
J_percept
+ lambda_s J_smooth
+ lambda_g J_gain
+ lambda_lr J_stereo_guard
+ lambda_h J_headroom

subject to per-frequency/per-channel physical authority:

a_ch(f) in {HOLD, CUT_ALLOWED, BOUNDED_BOOST_ALLOWED}

and hard loudspeaker/headroom/cancellation constraints.

A low LR caused by cancellation may forbid boost while excessive individual-channel or persistent energy may still permit attenuation. This is a required Plan-2.2/Gamma behavior.

## 4. Code modules to implement

Create Gamma PPM code in isolated modules before integrating with production filter rendering.

Suggested structure:

src/ppm_gamma/
  calibration.py
  auditory_frontend.py
  ideal_reference.py
  probes.py
  residual.py
  aggregation.py
  authority.py
  candidate_render.py
  optimizer.py
  diagnostics.py
  io.py

tests/gamma_ppm/
  test_identity.py
  test_known_gain.py
  test_known_band_error.py
  test_temporal_persistence.py
  test_fazenda_modal_sanity.py
  test_level_dependence.py
  test_field_condition.py
  test_channel_independence.py
  test_lr_cancellation.py
  test_unsupported_rolloff.py
  test_optimizer_recovery.py
  test_optimizer_refusal.py
  test_closed_loop.py
  test_reference_implementation.py

Gamma/artifacts/
  probes/
  synthetic/
  reports/

Do not modify the preserved Beta12.16 reference artifacts.

## 5. Implementation sequence

### STEP A — auditory front-end reference lock

1. Obtain/inspect at least two independent Moore/Glasberg/Schlittenlacher-compatible reference implementations.
2. Freeze exact algorithm/version/commit used for Gamma.
3. Confirm:
   - 32 kHz internal rate;
   - 1 ms output/update convention;
   - 0.25-Cam spacing;
   - free-field/frontal primary condition;
   - specific loudness is accessible before across-frequency summation;
   - 2018 temporal constants are used or explicitly patched/verified.
4. Build small reference vectors and compare outputs.
5. Store version/hash/provenance.

PASS before continuing: independent implementations/reference vectors agree within a preregistered numerical tolerance for the quantities Gamma uses.

### STEP B — calibrated pressure interface

Implement a single campaign calibration K.

Input:
- deterministic digital calibration probe;
- measured calibrated acoustic level;
- measured IR;
- 20 uPa reference.

Solve K so rendered probe pressure matches the measured pressure.

Rules:
- no per-file normalization;
- same K for L/R/LR and all repeats/states in campaign;
- retain absolute level into auditory model.

Synthetic test: +/-3 dB input produces correct pressure change.

Physical acceptance later: real -3.0 dB electrical calibration cut produces approximately -3.0 dB acoustic pressure without frequency-dependent shape invention.

### STEP C — ideal-reference builder

Build h_ideal from the already-frozen Gamma physical magnitude result.

Required:
- horizontal physical LR reference where authority exists;
- preserve explicitly unsupported LF/HF behavior;
- compact causal impulse;
- matched bulk arrival reference;
- no room resonant/reflection tail;
- no generalized phase target.

Freeze h_ideal before examining real-room PPM residuals.

### STEP D — deterministic probe bank

Generate and hash:
1. stationary shaped broadband noise;
2. ERB/Cam-spaced multitone or controlled stationary localization probe;
3. gated broadband bursts;
4. ERB-localized tone/noise bursts;
5. LF modal probes: 32, 40, 50, 63, 80, 100, 125, 160, 200, 250 Hz;
6. amplitude-modulated probes at several rates;
7. +/-3 dB known-gain probes;
8. held-out ecological music excerpts only for validation.

Freeze:
- sample rate;
- duration;
- random seeds;
- fade/envelope;
- digital RMS/peak;
- intended SPL;
- SHA256.

### STEP E — residual implementation

Implement M, I, R, D, L exactly as Section 2.

Derive epsilon_k from model near-threshold/numerical behavior using synthetic data only.

Required behavior:
- identity -> zero;
- correct sign;
- finite near silence;
- measured-only decay tail remains visible;
- no direct residual-to-EQ conversion.

### STEP F — audibility weight and robust loss

Generate threshold/near-threshold reference T_k from the chosen auditory model.

Test candidate monotonic W and robust rho on:
- numerical noise;
- subthreshold/near-threshold perturbations;
- known audible errors;
- long decay tails.

Freeze W, rho and constants using the synthetic suite before any real Gamma optimization.

### STEP G — synthetic validation

Run in this order:

G1 identity
G2 +3/-3 dB broadband gain
G3 known broad/narrow band errors, including historical 170-Hz case
G4 auditory-filter spread/sign
G5 progressively longer same-magnitude resonant decay
G6 Fazenda LF sanity 32-250 Hz
G7 calibrated level dependence
G8 free-field primary vs diffuse-field sensitivity
G9 deliberately different L/R errors
G10 LR cancellation with strong individual-channel energy
G11 unsupported LF rolloff/no-boost
G12 known admissible correction recovery
G13 inadmissible null-boost refusal
G14 rerender closed-loop objective reduction
G15 independent implementation/reference-vector cross-check

Produce a machine-readable report for every test.

NO ROOM AUTHORITY until all mandatory tests pass or an explicit documented exception is approved.

### STEP H — correction-authority interface

The PPM optimizer must consume, not invent, physical authority.

For each channel/frequency region provide:
- HOLD;
- CUT_ALLOWED with max cut;
- BOUNDED_BOOST_ALLOWED with max boost;
- headroom limit;
- loudspeaker-capability flag;
- cancellation/null flag;
- spatial-stability/confidence evidence.

PPM cannot override HOLD.

### STEP I — optimizer

Begin with low-dimensional smooth independent L/R log-magnitude control functions.

Determine control-point spacing from synthetic recovery vs overfit tests.

Implement hard constraints first; regularization second.

Freeze lambda_s, lambda_g, lambda_lr, lambda_h by synthetic recovery/refusal behavior, not by making the room result look smoother.

Optimizer output must include:
- theta_L/theta_R;
- predicted J before/after;
- per-class J before/after;
- worst-class change;
- max boost/cut;
- headroom;
- LR stereo-guard metrics;
- authority-mask contacts.

### STEP J — realizable FIR rendering

Map candidate C_L/C_R to 96-kHz realizable magnitude FIRs.

Verify:
- intended magnitude within tolerance;
- no accidental common L/R shaping;
- no generalized phase objective;
- peak/headroom constraints;
- Camilla compatibility;
- independent filenames/version prefix.

Rerun PPM on the actually rendered FIR response, not only the abstract optimizer controls.

### STEP K — numerical/experimental stopping rule

Numerical zero:
derive from identity/reference implementation tests.

Experimental floor:
derive from repeated physical Gamma measurements, mic repeatability, and calibration-cut repeatability.

Freeze stopping criterion before first real-room PPM optimization.

Stop when:
- no admissible candidate improves beyond the experimental floor; OR
- further improvement violates magnitude/stereo/headroom/authority constraints.

### STEP L — real Gamma PPM run

Only after Gamma physical magnitude is closed:

1. measure fresh L x3, R x3, actual LR x3 at fixed LP;
2. include required cloud/stability evidence from Gamma protocol;
3. verify campaign calibration;
4. load frozen h_ideal;
5. render frozen probe bank through fresh measured IRs;
6. compute baseline M/I/R and J;
7. inspect diagnostics for model/calibration failure;
8. load physical authority mask;
9. optimize independent C_L/C_R;
10. render candidate FIRs;
11. verify predicted rendered PPM and integrity;
12. package Camilla candidate;
13. deploy;
14. REW remeasure L/R/LR;
15. recompute PPM from measured corrected IRs;
16. compare measured J/per-class/worst-class;
17. accept only measured improvement with no integrity failure;
18. update from fresh corrected-state measurements;
19. repeat until frozen stopping rule;
20. freeze PPM.

Listening during this loop is artifact/model-failure validation only. Listening does not generate a target or tune PPM constants.

### STEP M — final common makeup gain

After PPM is frozen, calculate one common broadband L/R makeup gain using a separately frozen level metric and available headroom.

This is allowed because it is common global gain, not shared frequency-dependent correction.

Remeasure/verify after makeup gain if material to calibrated operating level.

### STEP N — phase handoff

Archive/freeze accepted magnitude+PPM state.

Only then create a separate phase branch/experiment. No phase result may retroactively redefine the accepted Gamma magnitude/PPM objective without reopening its validation.

## 6. Required outputs from every PPM run

Save:
- code commit SHA;
- auditory-model implementation/version/hash;
- configuration file;
- campaign calibration K and provenance;
- h_ideal hash;
- probe hashes and SPL levels;
- source IR hashes;
- authority-mask hash;
- M/I/R summary data;
- per-probe and per-class J;
- J_percept and J_worst;
- active/early/late losses;
- optimizer parameters and constraints;
- C_L/C_R;
- rendered FIR hashes;
- predicted before/after;
- measured before/after after deployment;
- integrity/headroom/stereo checks;
- PASS/FAIL decision and reason.

## 7. First commands/tasks when resuming tonight

Do NOT begin with room measurements.

Resume here:

1. Read:
   - Gamma/GAMMA_PPM_MATHEMATICAL_DESIGN_PROPOSED.md
   - Gamma/GAMMA_PPM_IMPLEMENTATION_RUNBOOK.md
   - Gamma/GAMMA_PPM_RESEARCH_DIRECTION.md
   - PPM_SPEC.yaml
2. Inspect current src/ppm and tests before adding Gamma modules.
3. Lock the exact Moore/Glasberg/Schlittenlacher reference implementation(s).
4. Implement only the auditory-front-end adapter/reference tests first.
5. Implement identity and +/-3 dB synthetic tests.
6. Do not proceed to optimizer work until the auditory front end and calibration behavior pass.
7. Then implement residual/weighting and temporal-persistence/Fazenda tests.
8. Only after the full synthetic suite passes implement the constrained independent-L/R optimizer.
9. Only after that return to the room and execute Gamma physical measurement/magnitude protocol followed by fresh PPM measurements.

## 8. Decision rule

If there is uncertainty tonight, prefer another falsifiable synthetic test over another tunable constant.

The room is validation data, not training data for PPM.
