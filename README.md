# Design Anything

**An AI design skill pack with a working 3D gallery.** Start with [APEX Studio](apex-studio/SKILL.md), choose a [specialist](apex-studio/routes.md), and use the gallery below to inspect the result.

[Install](#install-the-skills) · [51 project notes](research/README.md) · [Source coverage](research/Scope.md) · [Before and after](#one-brief-two-builds)

![Three finishes in the gallery](images/compare-desktop.png)

## Install the skills

From this repository run Python 3.10 or newer with an existing destination project. The installer adds the main skill and 15 specialists under the project's .agents/skills directory. It refuses to overwrite existing folders. Open a new session in a compatible agent. For manual use read the Markdown files directly.

    python3 tools/install.py /path/to/your-project

Try this brief

> Use apex-studio to make a responsive watch configurator. Start with one case, three materials and a visible price. Support keyboard rotation, compare finishes side by side and keep selection usable without WebGL. Show me mobile evidence and state what you could not test.

| Stage | Companion skills |
|---|---|
| Understand the brief | [Research](skills/design-research/SKILL.md), [Workflow](skills/design-workflow/SKILL.md), [Creative direction](skills/design-direction/SKILL.md) |
| Define the experience | [Design system](skills/design-system/SKILL.md), [Content](skills/design-content/SKILL.md), [Interface](skills/design-interface/SKILL.md) |
| Build | [Scene](skills/design-scene/SKILL.md), [Motion](skills/design-motion/SKILL.md), [Architecture](skills/design-architecture/SKILL.md), [Integration](skills/design-integration/SKILL.md) |
| Verify and ship | [Accessibility](skills/design-accessibility/SKILL.md), [Performance](skills/design-performance/SKILL.md), [Browser testing](skills/design-testing/SKILL.md), [Review](skills/design-review/SKILL.md), [Delivery](skills/design-delivery/SKILL.md) |

## Generate a working prototype

Copy [the example brief](apex-studio/brief.json), replace its content and choose a new destination directory. Python 3.10+ is sufficient.

    python3 apex-studio/scripts/engine.py apex-studio/brief.json prototype

Open prototype/index.html. The engine resolves theme aliases, adjusts solid text colors to meet 4.5 to 1 contrast, generates a fluid type scale and samples a damped spring for the opening motion. The project plan contains parallel task stages, transitive impact, viewport-specific camera distances and p75 summaries for supplied measurements. The starter is a static page. The interactive 3D gallery below is a separate implementation.

[Verification by repository](VERIFICATION.md) · [Engine checks](tools/test_engine.py) · [Optional tool adapters](apex-studio/scripts/bridge.py)

## Find a technique

Search original workflows and source locations, calculate a camera fit and text contrast, or test the pack. These commands use the Python standard library.

    python3 tools/find.py "scrolltrigger refresh" --limit 3
    python3 tools/studio.py --fit 2 900 680 36 --colors 55554d f6f5ef
    python3 tools/test_pack.py

The [catalog](research/catalog.tsv) records 4,154 paths and 2,879 distinct guide documents. The [line index](research/evidence.tsv) identifies 1,297 first mentions of selected mechanisms across 632 distinct documents. Read the [method and limitations](research/Scope.md) before reusing sources. The pack does not bundle the external tools or enable thousands of third-party instructions.

## Gallery demonstration

Use **Compare** to see all three finishes under the same lighting. Choosing a finish keeps the orientation. Escape closes the panel and returns focus. If the renderer is unavailable, nine still renders preserve the selection workflow.

<img src="images/compare-mobile.png" width="300" alt="Mobile finish picker showing chrome, copper and cobalt">

An interactive gallery of three digital sculptures. Drag to turn the work, try a different metal finish, or pause on a detail.

![Rotating Liquid Orbit in chrome](images/turn.gif)

## One brief, two builds

Build a responsive gallery where a visitor can explore a ring, a knot and a faceted stone. Both builds use Three.js r160. The first commit, tagged **baseline**, was built before explicitly applying [APEX Studio](apex-studio/SKILL.md) in this exercise. The same assistant had previously authored the skill. The second pass had additional iteration time, so this is a design walkthrough, not a controlled benchmark.

| [Original](before/index.html) | [APEX Studio pass](index.html) |
|---|---|
| ![Original desktop](images/before-desktop.png) | ![Redesigned desktop](images/after-desktop.png) |
| Centered gallery and a single square stage | Editorial type beside a full-size study |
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

With the server running, install Python packages playwright and Pillow plus Chromium. Run python3 verify.py in a second terminal. It regenerates the images and checks navigation, overflow, finish selection interactions, keyboard rotation, play, reset, finish comparison, focus restoration and a simulated unavailable renderer at 1440 × 900 and 390 × 844. The scripted capture requests reduced motion for both versions. This is a Chromium smoke test. It does not establish accessibility conformance or real-device performance.

The gallery runs without external requests. Three.js is included under its [MIT license](THREE-LICENSE.txt).
