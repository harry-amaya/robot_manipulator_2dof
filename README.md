# robot_manipulator_2dof

A 2-DOF planar robot manipulator: kinematics, dynamics, simulation and control.


## Status

In active development. 

* **Implemented:** Robot configuration and physical parameter definitions (`configuration.py`).
* **Planned:** Forward/inverse kinematics, system dynamics, simulation environment, and control algorithms.


## Setup
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e ".[dev]"
    ruff check .
    pytest

## Documentation
See [docs/README.md](docs/README.md).