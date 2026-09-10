from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Mapping, Optional
import hashlib
import re

import numpy as np


class Source(str, Enum):
    L = "L"
    R = "R"
    LR = "LR"


class MeasurementRole(str, Enum):
    LISTENING_POSITION = "LP"
    OFFSET = "OFFSET"


@dataclass(frozen=True)
class SpatialOffset:
    dx_m: float = 0.0
    dy_m: float = 0.0
    dz_m: float = 0.0

    @property
    def is_zero(self) -> bool:
        return self.dx_m == 0.0 and self.dy_m == 0.0 and self.dz_m == 0.0


@dataclass(frozen=True)
class MeasurementSession:
    """Metadata shared by measurements acquired under one unchanged setup.

    REW supplies technical metadata in each export. This object stores the minimum
    external facts REW cannot know reliably enough for PPM provenance.
    """

    session_id: str
    active_filter: str
    reference_noise_dba_slow: float
    generator_level_dbfs: float
    notes: str = ""


@dataclass(frozen=True)
class RewMeasurement:
    """Immutable canonical representation of one REW text impulse export."""

    impulse: np.ndarray
    sample_rate_hz: float
    source: Source
    role: MeasurementRole
    repeat_index: int
    session: MeasurementSession
    offset: SpatialOffset = field(default_factory=SpatialOffset)
    data_offset_db: Optional[float] = None
    sweep_level_dbfs: Optional[float] = None
    timing_reference: Optional[str] = None
    source_filename: str = ""
    source_sha256: str = ""
    rew_headers: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        arr = np.asarray(self.impulse, dtype=np.float64)
        if arr.ndim != 1 or arr.size == 0:
            raise ValueError("impulse must be a non-empty 1-D array")
        if not np.all(np.isfinite(arr)):
            raise ValueError("impulse contains non-finite samples")
        if self.sample_rate_hz <= 0:
            raise ValueError("sample_rate_hz must be positive")
        if self.repeat_index < 1:
            raise ValueError("repeat_index is 1-based and must be >= 1")
        if self.role is MeasurementRole.LISTENING_POSITION and not self.offset.is_zero:
            raise ValueError("LP measurements must have zero spatial offset")
        if self.role is MeasurementRole.OFFSET and self.offset.is_zero:
            raise ValueError("OFFSET measurements require a non-zero spatial offset")
        object.__setattr__(self, "impulse", arr.copy())
        self.impulse.setflags(write=False)

    @property
    def sample_interval_s(self) -> float:
        return 1.0 / self.sample_rate_hz

    @property
    def duration_s(self) -> float:
        return self.impulse.size / self.sample_rate_hz

    @property
    def human_label(self) -> str:
        if self.role is MeasurementRole.LISTENING_POSITION:
            return f"LP {self.source.value} #{self.repeat_index}"
        parts = []
        for value, pos, neg in (
            (self.offset.dx_m, "right", "left"),
            (self.offset.dy_m, "forward", "back"),
            (self.offset.dz_m, "up", "down"),
        ):
            if value:
                parts.append(f"{abs(value) / 0.0254:.3g} in {pos if value > 0 else neg}")
        return f"LP {' + '.join(parts)} {self.source.value} #{self.repeat_index}"


_SAMPLE_INTERVAL_RE = re.compile(r"Sample interval\s*[:=]?\s*([0-9eE+\-.]+)", re.I)
_DATA_OFFSET_RE = re.compile(r"Data offset\s*[:=]?\s*([0-9eE+\-.]+)", re.I)
_SWEEP_LEVEL_RE = re.compile(r"(?:Sweep level|Level)\s*[:=]?\s*([0-9eE+\-.]+)\s*dBFS", re.I)
_TIMING_RE = re.compile(r"(?:Acoustic timing reference|Timing reference)\s*[:=]?\s*(.+)$", re.I)


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _first_float(text: str) -> float:
    return float(text.strip().split()[0])


def parse_rew_text(
    path: str | Path,
    *,
    source: Source,
    role: MeasurementRole,
    repeat_index: int,
    session: MeasurementSession,
    offset: SpatialOffset | None = None,
) -> RewMeasurement:
    """Parse a REW text impulse export without changing rate, timing, or samples.

    The parser intentionally does *not* resample, peak-align, window, normalize,
    minimum-phase transform, or otherwise modify the source impulse.
    """

    path = Path(path)
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()

    sample_interval_s: Optional[float] = None
    data_offset_db: Optional[float] = None
    sweep_level_dbfs: Optional[float] = None
    timing_reference: Optional[str] = None
    headers: dict[str, str] = {}
    data: list[float] = []
    in_data = False

    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue

        if line.startswith("*") and "Data start" in line:
            in_data = True
            continue

        if not in_data:
            headers[f"line_{len(headers)+1}"] = raw_line
            match = _SAMPLE_INTERVAL_RE.search(line)
            if match:
                sample_interval_s = float(match.group(1))
            match = _DATA_OFFSET_RE.search(line)
            if match:
                data_offset_db = float(match.group(1))
            match = _SWEEP_LEVEL_RE.search(line)
            if match:
                sweep_level_dbfs = float(match.group(1))
            match = _TIMING_RE.search(line)
            if match:
                timing_reference = match.group(1).strip()
            continue

        if line.startswith("*"):
            continue
        try:
            data.append(_first_float(line))
        except (ValueError, IndexError):
            raise ValueError(f"Invalid impulse sample in {path.name}: {raw_line!r}") from None

    if sample_interval_s is None or not np.isfinite(sample_interval_s) or sample_interval_s <= 0:
        raise ValueError(f"REW sample interval missing or invalid in {path.name}")
    if not data:
        raise ValueError(f"REW impulse data missing in {path.name}")

    sample_rate_hz = 1.0 / sample_interval_s

    return RewMeasurement(
        impulse=np.asarray(data, dtype=np.float64),
        sample_rate_hz=sample_rate_hz,
        source=source,
        role=role,
        repeat_index=repeat_index,
        session=session,
        offset=offset or SpatialOffset(),
        data_offset_db=data_offset_db,
        sweep_level_dbfs=sweep_level_dbfs,
        timing_reference=timing_reference,
        source_filename=path.name,
        source_sha256=_sha256(path),
        rew_headers=headers,
    )


def validate_repeat_group(measurements: list[RewMeasurement], required_repeats: int = 3) -> None:
    """Validate one repeated measurement condition.

    A condition means identical session, source, role, offset, and native sample rate.
    Three repeats are the current research protocol so within-position repeatability
    can be separated from actual spatial variation.
    """

    if len(measurements) != required_repeats:
        raise ValueError(f"Expected exactly {required_repeats} repeats, got {len(measurements)}")
    first = measurements[0]
    keys = {
        (
            m.session.session_id,
            m.source,
            m.role,
            m.offset,
            round(m.sample_rate_hz, 9),
        )
        for m in measurements
    }
    if len(keys) != 1:
        raise ValueError("Repeat group mixes measurement conditions")
    indices = sorted(m.repeat_index for m in measurements)
    if indices != list(range(1, required_repeats + 1)):
        raise ValueError(f"Repeat indices must be 1..{required_repeats}; got {indices}")


def assert_independent_fir_source(source: Source) -> None:
    """Prevent LR measurements from becoming a source for independent L/R FIR design."""
    if source is Source.LR:
        raise ValueError("LR is diagnostic/stereo evidence and cannot be the sole source for L/R FIR derivation")
