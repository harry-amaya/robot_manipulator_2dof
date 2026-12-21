"""Arm and simulation configuration. Symbols follow docs/notation.md."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ArmParameters:
    l1: float
    l2: float
    lc1: float
    lc2: float
    m1: float
    m2: float
    i1: float
    i2: float
    b1: float = 0.0
    b2: float = 0.0
    gravity: float = 9.81

    def __post_init__(self) -> None:
        for name in ("l1", "l2", "m1", "m2"):
            if getattr(self, name) <= 0:
                raise ValueError(f"{name} must be positive")
        for name in ("i1", "i2", "b1", "b2", "gravity"):
            if getattr(self, name) < 0:
                raise ValueError(f"{name} must be non-negative")
        if not 0 <= self.lc1 <= self.l1:
            raise ValueError("lc1 must lie within [0, l1]")
        if not 0 <= self.lc2 <= self.l2:
            raise ValueError("lc2 must lie within [0, l2]")


@dataclass(frozen=True)
class SimulationConfig:
    dt: float = 0.001
    duration: float = 5.0

    def __post_init__(self) -> None:
        if self.dt <= 0:
            raise ValueError("dt must be positive")
        if self.duration <= 0:
            raise ValueError("duration must be positive")
        if self.dt > self.duration:
            raise ValueError("dt must not exceed duration")

    @property
    def steps(self) -> int:
        return round(self.duration / self.dt)