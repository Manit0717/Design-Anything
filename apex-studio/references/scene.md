# Spatial design

Choose the simplest representation that answers the visitor's question. Use a still for mood, a turntable for shape, an exploded view for assembly. Sketch silhouette, camera, key light, negative space and interaction limits before building materials.

## Camera and lighting
Normalize units and move the orbit pivot to the object's visual center. Fit a bounding sphere of radius r at distance r / sin(halfAngle), using the smaller horizontal or vertical field of view. Add space for motion and recompute on resize. Set near and far planes around actual depth. Keep perspective moderate for product proportions. Use orthographic projection for technical comparisons.
Check a neutral clay render first. Use a broad angled key, weaker fill and a rim separating the silhouette. Ground floating objects only where physically appropriate. For PBR, use sRGB for color maps and linear data for normals and roughness. Inspect highlights at both exposure extremes.

## Rendering
For React Three Fiber, mount Canvas inside a reserved container, load GLB assets behind a fallback and use demand rendering for idle scenes. Keep per-frame transforms in refs. For Three.js release owned buffers, textures, materials and renderer on teardown. Reuse geometry and instance identical parts. Profile draw calls before changing polygon count. Cap pixel ratio around 1.5 initially. Watch frame time during interaction and reduce shadows, postprocessing and resolution in that order if GPU bound.
For shaders start with a flat diagnostic color, then visualize UVs and normals. Add bounded displacement and update normals consistently. Use elapsed seconds and clamp delta after tab suspension. Avoid flashing. Test context loss with a poster and retry control.

## Interaction
Use a bounded orbit with pointer capture and vertical page scrolling available. Offer buttons or a labeled slider for keyboard and touch. Stop animation offscreen. Give meaningful spatial data an equivalent textual description. Check initial, midway and final views with all overlays present.
The included study rotates sampled points in 3D around a vertical axis, applies perspective, and draws from back to front. It demonstrates depth without a GPU library. Use a mesh renderer for occlusion, realistic materials or detailed model inspection.
