# Notation and conventions

**Status:** draft
**Used by:** all documents in `docs/`
**Implemented in:** `src/manipulator/configuration.py`

## 1. Purpose

This document defines the symbols, units, frames and sign conventions used
throughout the project. Derivations, code and tests all follow it. If a
convention changes, change it here first.

## 2. Modelling assumptions

- The arm moves in a single vertical plane.
- There are two revolute joints and two rigid links.
- The base is fixed to the world.
- Link mass is distributed along the link, so each link has a centre of mass
  (COM) and a scalar moment of inertia about it.
- Joint friction is viscous (proportional to joint velocity).
- All quantities are in SI units.

## 3. Frames and angles

- **World frame:** origin at the base joint. The $x$-axis points right and the
  $y$-axis points up.
- **Gravity:** acts in the $-y$ direction, with magnitude $g$.
- **Positive rotation:** anticlockwise, viewed with $x$ to the right and $y$ up.
- **$q_1$:** angle of link 1 measured from the $+x$ axis.
- **$q_2$:** angle of link 2 measured relative to link 1, not relative to the
  $x$-axis.
- **Zero configuration:** $q_1 = q_2 = 0$ places both links along the $+x$
  axis, so the arm is fully stretched.

The absolute orientation of link 2 is $q_1 + q_2$.

## 4. Symbols

### Joint variables

| Symbol | Meaning | Unit | Code name |
|---|---|---|---|
| $q_1, q_2$ | Joint angles | rad | `q` (array, shape `(2,)`) |
| $\dot q_1, \dot q_2$ | Joint velocities | rad/s | `qd` |
| $\ddot q_1, \ddot q_2$ | Joint accelerations | rad/s² | `qdd` |
| $\tau_1, \tau_2$ | Joint torques | N·m | `tau` |

### Arm parameters

| Symbol | Meaning | Unit | Code name |
|---|---|---|---|
| $L_1, L_2$ | Link lengths | m | `l1`, `l2` |
| $r_1, r_2$ | Distance from joint to COM along each link | m | `lc1`, `lc2` |
| $m_1, m_2$ | Link masses | kg | `m1`, `m2` |
| $I_1, I_2$ | Moment of inertia about each link's COM | kg·m² | `i1`, `i2` |
| $b_1, b_2$ | Viscous joint damping | N·m·s/rad | `b1`, `b2` |
| $g$ | Gravitational acceleration | m/s² | `gravity` (default `9.81`) |

### Task space

| Symbol | Meaning | Unit | Code name |
|---|---|---|---|
| $x, y$ | End-effector position | m | `x`, `y` |
| $\mathbf{p}$ | End-effector position vector $[x, y]^\top$ | m | `p` |
| $\dot{\mathbf{p}}$ | End-effector velocity | m/s | `pd` |
| $r$ | Distance from base to target, $\sqrt{x^2 + y^2}$ | m | `r` |

### Dynamics

| Symbol | Meaning | Code name |
|---|---|---|
| $M(q)$ | Mass (inertia) matrix, $2 \times 2$, symmetric positive definite | `mass_matrix` |
| $C(q,\dot q)$ | Coriolis and centrifugal matrix | `coriolis_matrix` |
| $\mathbf{g}(q)$ | Gravity torque vector | `gravity_vector` |
| $D$ | Damping matrix, $\operatorname{diag}(b_1, b_2)$ | `damping_matrix` |
| $J(q)$ | End-effector Jacobian, $2 \times 2$ | `jacobian` |

Equation of motion:

\[
M(q)\ddot q + C(q,\dot q)\dot q + D\dot q + \mathbf{g}(q) = \boldsymbol{\tau}
\]

## 5. Shorthand

To keep equations short, derivations may use:

\[
c_1 = \cos q_1,\quad s_1 = \sin q_1,\quad
c_{12} = \cos(q_1 + q_2),\quad s_{12} = \sin(q_1 + q_2)
\]

Use this shorthand only after defining it in the document where it appears.

## 6. Inverse kinematics branches

For a reachable target, the two solutions are distinguished by the sign of
$q_2$:

| Branch | Condition |
|---|---|
| Positive elbow | $q_2 \ge 0$ |
| Negative elbow | $q_2 \le 0$ |

At $q_2 = 0$ the arm is fully stretched and the two branches coincide.
The code names these `Elbow.POSITIVE` and `Elbow.NEGATIVE`. Which one looks like
"elbow up" depends on where the target is, so the sign is the definition.

## 7. Workspace

For $L_1 \ne L_2$, the reachable region is an annulus:

\[
|L_1 - L_2| \le r \le L_1 + L_2
\]

## 8. Typography rules

- Joint coordinates are $q_1, q_2$. Do not mix in $\theta$.
- Vectors and matrices are written as $q$, $M(q)$, $J(q)$. Use bold only
  for $\mathbf{p}$, $\mathbf{g}$ and $\boldsymbol{\tau}$ when a vector
  needs to be distinguished from a scalar.
- Angles in code are radians. Convert degrees only at the user interface.
- Write $\cos q_1$, not $\cos\theta_1$ or $\cos{}q_1$.

## 9. Change log

| Date | Change |
|---|---|
| 2026-12-21 | Initial version. |