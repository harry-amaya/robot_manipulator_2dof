from dataclasses import dataclass


@dataclass(frozen=True)
class ArmParameters:
    """Physical parameters for a two-link planar manipulator."""

    link_lengths: tuple[float, float]
    link_masses: tuple[float, float]
    link_inertias: tuple[float, float]
    joint_damping: tuple[float, float]
    gravity: float = 9.81