# PPM implementation modules

Implementation will be built only after each module's assumptions and tests are reviewed.

Planned modules:

- `measurement_io.py` - REW/raw IR parsing, metadata, calibration frames
- `acoustic_reference.py` - broad-response representation and 20 Hz-20 kHz acoustic zero
- `event_catalog.py` - feature classification and correction authority
- `phase.py` - stable attributable excess-phase analysis/correction
- `probe_bank.py` - deterministic perceptual probe generation/loading
- `auditory_frontend.py` - auditory spectral analysis / excitation
- `specific_loudness.py` - specific-loudness transform
- `temporal_model.py` - time-varying integration/reduction
- `ppm_engine.py` - measured-vs-ideal frequency-resolved residual
- `fir.py` - physically constrained FIR rendering and verification
- `optimizer.py` - closed-loop candidate generation/rerender/acceptance
- `diagnostics.py` - plots, audits, uncertainty and regression outputs

No module should silently invent psychoacoustic coefficients. Published mechanisms, project engineering rules, and unresolved hypotheses must remain distinguishable in code/configuration.
