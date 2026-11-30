# Documentation

This folder documents the mathematical model, control methods, environment
design, and experimental evaluation for the 2-DOF planar robot manipulator.

The implementation lives in `src/manipulator/`; these documents explain the
assumptions, derivations, design decisions, and evaluation methodology behind
that implementation.

## Contents

- **Kinematics**: coordinate frames, joint-angle conventions,
  forward and inverse kinematics, and the end-effector Jacobian.
- **Dynamics**: physical assumptions, equations of motion, and
  derivation of the manipulator model.
- **Control**: joint-space PD control, trajectory tracking, and
  controller-gain selection.
- **Environment**: Gymnasium interface, observation and action
  spaces, reward function, episode termination, and reset behaviour.
- **Experiments**: evaluation protocol, metrics, baselines,
  results, and limitations.

## Reading order

Read the documents in implementation order:

1. Kinematics
2. Dynamics
3. Control
4. Environment
5. Experiments

## Status

Documentation is developed alongside the implementation. A document may
initially contain only its scope and planned contents; it is updated in the
same commit as the corresponding implementation.