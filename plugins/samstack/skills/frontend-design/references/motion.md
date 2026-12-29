# Motion and gesture

Reached from [`SKILL.md`](../SKILL.md) when something moves or can be touched.

## Rules

- Feedback on pointer-down, not release; update 1:1 with the pointer throughout a drag. Keep the grab offset (`setPointerCapture`, and track a short position/time history for release velocity).
- Never lock input during a transition. On interrupt, start the new animation from the **presentation** (on-screen) value, not the target.
- No CSS transitions or `@keyframes` for anything gesture-driven; use a spring library that re-targets carrying current velocity.
- Decompose 2D motion into independent X and Y springs.
- Enter and exit along the same path; anchor popovers and sheets to their trigger (`transform-origin`).
- Tap/drag hysteresis ~10 px; recognise gestures in parallel from the first move; pay the double-tap delay only where double-tap exists.
- Visual, sound and haptic fire on the same frame.

## Springs

Think in damping ratio and response (seconds to target, not a duration). Default `1.0` damping; add bounce (~`0.8`) only when the gesture carried momentum.

| Interaction | Damping | Response |
| --- | --- | --- |
| Move / reposition (PiP) | `1.0` | `0.4` |
| Rotation | `0.8` | `0.4` |
| Drawer / sheet | `0.8` | `0.3` |

Motion: `{ type: 'spring', bounce: 0, duration: 0.4 }` default; `bounce: 0.2` after a flick.

## Velocity handoff

Pass release velocity as the spring's initial velocity. APIs wanting relative velocity: `relativeVelocity = gestureVelocity / (targetValue − currentValue)`. Motion takes absolute px/s via `velocity`.

## Momentum projection

Snap to the target nearest the projected endpoint, not the release point. Apple's form (not `v²/2a`):

```js
function project(initialVelocity /* px/s */, decelerationRate = 0.998) {
  return (initialVelocity / 1000) * decelerationRate / (1 - decelerationRate);
}
```

`0.99` for snappier.

## Rubber-banding

```js
function rubberband(overshoot, dimension, constant = 0.55) {
  return (overshoot * dimension * constant) / (dimension + constant * Math.abs(overshoot));
}
```
