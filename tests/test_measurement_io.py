from pathlib import Path
import numpy as np
import pytest

from ppm.measurement_io import (
    MeasurementRole,
    MeasurementSession,
    RewMeasurement,
    Source,
    SpatialOffset,
    assert_independent_fir_source,
    parse_rew_text,
    validate_repeat_group,
)


def _session() -> MeasurementSession:
    return MeasurementSession(
        session_id="test-session",
        active_filter="RAW",
        reference_noise_dba_slow=70.0,
        generator_level_dbfs=-12.0,
    )


def _write_rew(tmp_path: Path, name: str = "test.txt") -> Path:
    p = tmp_path / name
    p.write_text(
        """* REW test export
Sample interval 0.0000104166666666667 // 96000 Hz
Data offset 124.544 dB
Sweep level -12 dBFS
Acoustic timing reference enabled
* Data start
0.0
0.25
1.0
0.25
0.0
""",
        encoding="utf-8",
    )
    return p


def test_parse_preserves_native_samples_rate_and_timing(tmp_path):
    path = _write_rew(tmp_path)
    m = parse_rew_text(
        path,
        source=Source.L,
        role=MeasurementRole.LISTENING_POSITION,
        repeat_index=1,
        session=_session(),
    )
    assert m.sample_rate_hz == pytest.approx(96000.0)
    assert np.array_equal(m.impulse, np.array([0.0, 0.25, 1.0, 0.25, 0.0]))
    assert m.data_offset_db == pytest.approx(124.544)
    assert m.sweep_level_dbfs == pytest.approx(-12.0)
    assert m.timing_reference == "enabled"
    assert m.source_filename == "test.txt"
    assert len(m.source_sha256) == 64


def test_impulse_is_immutable(tmp_path):
    m = parse_rew_text(
        _write_rew(tmp_path), source=Source.L, role=MeasurementRole.LISTENING_POSITION,
        repeat_index=1, session=_session()
    )
    with pytest.raises(ValueError):
        m.impulse[0] = 1.0


def test_lp_cannot_have_nonzero_offset():
    with pytest.raises(ValueError):
        RewMeasurement(
            impulse=np.array([1.0]), sample_rate_hz=48000, source=Source.L,
            role=MeasurementRole.LISTENING_POSITION, repeat_index=1,
            session=_session(), offset=SpatialOffset(dx_m=0.0762)
        )


def test_offset_requires_nonzero_offset():
    with pytest.raises(ValueError):
        RewMeasurement(
            impulse=np.array([1.0]), sample_rate_hz=48000, source=Source.L,
            role=MeasurementRole.OFFSET, repeat_index=1, session=_session()
        )


def test_human_label_uses_lp_offset_source_and_repeat():
    m = RewMeasurement(
        impulse=np.array([1.0]), sample_rate_hz=48000, source=Source.R,
        role=MeasurementRole.OFFSET, repeat_index=2, session=_session(),
        offset=SpatialOffset(dx_m=0.0762)
    )
    assert m.human_label == "LP 3 in right R #2"


def test_three_repeat_group_required():
    ms = [
        RewMeasurement(
            impulse=np.array([1.0]), sample_rate_hz=96000, source=Source.L,
            role=MeasurementRole.LISTENING_POSITION, repeat_index=i,
            session=_session()
        )
        for i in (1, 2, 3)
    ]
    validate_repeat_group(ms)
    with pytest.raises(ValueError):
        validate_repeat_group(ms[:2])


def test_repeat_group_rejects_mixed_conditions():
    ms = [
        RewMeasurement(
            impulse=np.array([1.0]), sample_rate_hz=96000, source=Source.L,
            role=MeasurementRole.LISTENING_POSITION, repeat_index=1,
            session=_session()
        ),
        RewMeasurement(
            impulse=np.array([1.0]), sample_rate_hz=96000, source=Source.R,
            role=MeasurementRole.LISTENING_POSITION, repeat_index=2,
            session=_session()
        ),
        RewMeasurement(
            impulse=np.array([1.0]), sample_rate_hz=96000, source=Source.L,
            role=MeasurementRole.LISTENING_POSITION, repeat_index=3,
            session=_session()
        ),
    ]
    with pytest.raises(ValueError):
        validate_repeat_group(ms)


def test_lr_cannot_be_independent_fir_source():
    assert_independent_fir_source(Source.L)
    assert_independent_fir_source(Source.R)
    with pytest.raises(ValueError):
        assert_independent_fir_source(Source.LR)


def test_parser_rejects_missing_sample_interval(tmp_path):
    p = tmp_path / "bad.txt"
    p.write_text("* Data start\n1.0\n", encoding="utf-8")
    with pytest.raises(ValueError):
        parse_rew_text(
            p, source=Source.L, role=MeasurementRole.LISTENING_POSITION,
            repeat_index=1, session=_session()
        )
