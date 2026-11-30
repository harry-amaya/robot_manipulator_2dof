# Robot Manipulator: 2-DOF Planar Arm

A lightweight, reproducible project for modelling, controlling, and learning
to control a two-link planar robot manipulator.

## Goals

- Implement forward and inverse kinematics.
- Derive and simulate manipulator dynamics.
- Implement a classical PD tracking controller.
- Provide a Gymnasium-compatible environment.
- Add a learning-based controller as a later extension.

## Status

Work in progress.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Running tests

```bash
pytest
```