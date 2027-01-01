# Design Anything

An interactive gallery of three digital sculptures. Drag to turn the work, try a different metal finish, or pause on a detail.

![Rotating Liquid Orbit in chrome](images/turn.gif)

## One brief, two builds

Build a responsive gallery where a visitor can explore a ring, a knot and a faceted stone. Both builds use Three.js r160. The first commit, tagged **baseline**, was built before explicitly applying [APEX Studio](apex-studio/SKILL.md) in this exercise. The same assistant had previously authored the skill. The second pass had additional iteration time, so this is a design walkthrough, not a controlled benchmark.

| [Original](before/index.html) | [APEX Studio pass](index.html) |
|---|---|
| ![Original desktop](images/before-desktop.png) | ![Redesigned desktop](images/after-desktop.png) |
| Centered gallery and uniform cards | Editorial type beside a full-size study |
| Surface normals mapped to color | Custom lighting shader with chrome, copper and cobalt finishes |
| Continuous spin and next button | Pause, reset, drag, arrow keys and two-way navigation |
| WebGL required | Still renders when WebGL initialization fails |
| Automatic motion | Starts still when reduced motion is requested |

### Mobile views

<img src="images/before-mobile.png" width="38%" alt="Original mobile gallery"> <img src="images/after-mobile.png" width="38%" alt="APEX mobile gallery">

### Material studies

<img src="images/form0-0.png" width="32%" alt="Chrome ring"><img src="images/form1-1.png" width="32%" alt="Copper knot"><img src="images/form2-2.png" width="32%" alt="Cobalt stone">

## Run locally

Download and extract the repository. Open index.html or serve the folder with the command below and visit http://localhost:8456. Choose View original for the baseline. Focus the sculpture and use arrow keys to inspect a detail.

    python3 -m http.server 8456 --bind 127.0.0.1

## Reproduce the comparison

With the server running, install Python packages playwright and Pillow plus Chromium. Run python3 verify.py in a second terminal. It regenerates the images and checks navigation, overflow, finish selection interactions, keyboard rotation, play and reset at 1440 × 900 and 390 × 844. The scripted capture requests reduced motion for both versions. This is a Chromium smoke test. It does not establish accessibility conformance or real-device performance.

The gallery runs without external requests. Three.js is included under its [MIT license](THREE-LICENSE.txt).
