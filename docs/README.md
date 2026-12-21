# Documentation

Technical documentation for the 2-DOF planar manipulator. Each document
follows the same structure: purpose, assumptions, setup, derivation, result,
implementation mapping, validation, and limitations.

## Reading order

1. [notation.md](notation.md): symbols, frames, units and sign conventions.
   Read this first, because every other document uses it.

## Planned documents

These do not exist yet. Each is added in the commit that implements it.

- `kinematics.md`: forward and inverse kinematics between joint space and end-effector space, and the Jacobian that relates their velocities.
- `dynamics.md`: Lagrangian derivation of the equations of motion.
- `simulation.md`: numerical integration and the simulation loop.
- `control.md`: joint-space and task-space controllers.
- `numerical_methods.md`: finite differences, dual numbers and other methods used for validation.

## Status

| Document | Status | Implemented in |
|---|---|---|
| [notation.md](notation.md) | draft | `src/manipulator/configuration.py` |

Status values:

- **draft**: written, but not yet backed by passing tests.
- **derived**: derivation checked by hand, with code in progress.
- **validated**: implemented, and the tests listed in the document pass.

## Conventions

- Equations are written in LaTeX and numbered by topic, for example for
  kinematics and for dynamics.
- Each document links to the source file and the tests that check it.
- If a convention changes, I will update `notation.md` first and then the other documents.