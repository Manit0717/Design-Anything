---
name: design-motion
description: Create gesture-driven motion, scroll sequences and reversible transitions.
---
# Motion

## Inputs and plan

Choose the gesture and intended consequence. Identify the single owner of each property. Specify the start, settled and interrupted state.

## Implementation exercise

For a drawer use progress p = clamp(0, 1, dragDistance / drawerWidth). Estimate velocity over the last 80ms and project p forward by 150ms before choosing the nearest end. Keep all distances in CSS pixels and time in seconds. Cancel on lost capture. For scroll use (scrollY - start) / max(1, end - start), clamped to the unit interval. Recompute start and end on content resize. With GSAP group tweens by context, with Motion use layout transitions only where geometry changes.

## Acceptance

Provide a reduced-motion state without translation. Test fast reversals, route removal mid-animation, touch cancellation and keyboard activation.

### Gesture response

Track displacement during contact. Settle using distance and velocity after release. Let interruption resume from the current position.

Check — Reverse a drag halfway and verify continuity.

[Related project 44](https://github.com/emilkowalski/skills/tree/3ee2f065beba5b627beba0217d79d17b9c2a8423)

### Timeline choreography

Use a common timeline label for related actions. Scope effects to the owning view and revert on unmount.

Check — A remount produces one animation per trigger.

[Related project 47](https://github.com/greensock/gsap-skills/tree/aed9cfd3277740755f6bfc1155c7aa645403b760)

### Transition selection

Map each state change to a consistent duration, property and easing. Provide an immediate alternative.

Check — Rapid open-close cycles end with focus and visibility aligned.

[Related project 48](https://github.com/Jakubantalik/transitions.dev/tree/cc33d357f8b58122b30d722fd08468a16ca30716)

### Scroll measurement

Separate measuring start and end positions from updating progress. Refresh measurements after layout changes.

Check — Late font loading does not displace the final frame.

[Related project 50](https://github.com/greensock/GSAP/tree/5e6c35ff8eedea12d4f229129def635277d8b0f2)

## ScrollTrigger refresh and cleanup

After fonts, an expanding panel or a route change alters geometry, schedule a single ScrollTrigger.refresh() after the new layout settles. Avoid measuring on every scroll. Create upstream pins before downstream triggers so pin spacing is reflected in their positions. For a pinned sequence test entering midway from a deep link, leaving in reverse and resizing while pinned. On teardown revert only this view's context. Leave unrelated animation instances intact.
