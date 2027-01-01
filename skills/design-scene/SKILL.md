---
name: design-scene
description: Build interactive 3D product inspection, lighting and shader effects.
---
# Scene

## Inputs and plan

Define which product fact needs depth. Decide whether to use a real mesh, procedural geometry or a poster. Reserve the viewport and design a static equivalent before loading WebGL.

## Implementation exercise

Construct a ring from major angle u and tube angle v. Vary the tube radius periodically with integer multiples of u and v so the seam closes. Recompute normals and bounds. Rotate normals into view space before reflecting the eye vector. Blend broad studio bands with narrow highlights. For framing use a bounding sphere divided by the sine of the smaller half field of view. Cap pixel ratio and measure on touch hardware. Release geometry, textures, animation loops and listeners when unmounting.

## Acceptance

Deliver three angles, keyboard and pointer controls, an accessible name and a fallback render. Force context failure, inspect the seam at high zoom and verify that material selections survive a resize.

## WebGL and Three.js implementation

For a shader-driven surface use a periodic parametric grid with the same first and last positions on both axes. Average duplicated seam normals before applying a high-gloss material. For a Three.js turntable store radians per second and cap the simulation time step after tab suspension. For React Three Fiber keep the renderer inside a sized client island. Use demand frames for still scenes and invalidate after changing material uniforms. A poster must expose the current finish in its accessible description.
