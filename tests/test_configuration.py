import dataclasses

import pytest

from manipulator.configuration import ArmParameters, SimulationConfig


def make_arm(**overrides) -> ArmParameters:
    values = dict(
        l1=1.0, l2=0.8, lc1=0.5, lc2=0.4,
        m1=2.0, m2=1.5, i1=0.17, i2=0.08,
    )
    values.update(overrides)
    return ArmParameters(**values)


def test_arm_defaults():
    arm = make_arm()
    assert arm.gravity == 9.81
    assert arm.b1 == 0.0
    assert arm.b2 == 0.0


def test_arm_is_frozen():
    arm = make_arm()
    with pytest.raises(dataclasses.FrozenInstanceError):
        arm.l1 = 2.0


@pytest.mark.parametrize("name", ["l1", "l2", "m1", "m2"])
@pytest.mark.parametrize("value", [0.0, -1.0])
def test_arm_rejects_non_positive(name, value):
    with pytest.raises(ValueError):
        make_arm(**{name: value})


@pytest.mark.parametrize("name", ["i1", "i2", "b1", "b2", "gravity"])
def test_arm_rejects_negative(name):
    with pytest.raises(ValueError):
        make_arm(**{name: -0.1})


def test_arm_rejects_com_outside_link():
    with pytest.raises(ValueError):
        make_arm(lc1=1.5)
    with pytest.raises(ValueError):
        make_arm(lc2=-0.1)


def test_simulation_defaults():
    config = SimulationConfig()
    assert config.dt == 0.001
    assert config.steps == 5000


@pytest.mark.parametrize("dt", [0.0, -0.01])
def test_simulation_rejects_bad_dt(dt):
    with pytest.raises(ValueError):
        SimulationConfig(dt=dt)


def test_simulation_rejects_dt_above_duration():
    with pytest.raises(ValueError):
        SimulationConfig(dt=2.0, duration=1.0)