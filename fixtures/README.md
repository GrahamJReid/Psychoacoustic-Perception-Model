# PPM fixtures

Fixtures are frozen inputs and expected outputs used to make the model reproducible.

Planned fixture groups:

- `identity/` - ideal impulse responses and zero-residual expectations
- `synthetic/` - known gain, known-band, phase, persistence, and cancellation cases
- `probes/` - deterministic frozen auditory probes with recorded seed/version
- `measurements/` - selected raw and corrected-state measurement subsets approved for regression use
- `expected/` - versioned expected outputs and tolerances

Large/binary measurement assets should not be added casually. Before committing them, decide whether they belong directly in Git, Git LFS, or an external immutable archive with hashes/manifests stored here.

Every fixture should record provenance, sample rate, calibration assumptions, and the model version that established its expected output.
