# Repository techniques

Each entry is an original application idea and acceptance check. Links identify the reviewed snapshots. These are not claims that every upstream feature was ported.

## 01 · [learn-claude-code](https://github.com/shareAI-lab/learn-claude-code/tree/448c75bb596917ad196cc1fb7558f459c5c50fdd) — Agent loops

Separate the next action, tool result and stop condition. Cap retries and preserve a failure example.

Check — A rejected build leaves a useful diagnostic rather than an endless retry.

[workflow skill](../skills/design-workflow/SKILL.md) · MIT signal

## 02 · [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) — Scope control

Write one user outcome and the smallest change that proves it. Challenge speculative configuration with a second concrete use.

Check — Remove the new option and identify the test that actually fails.

[workflow skill](../skills/design-workflow/SKILL.md) · MIT per README

## 03 · [superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) — Incremental delivery

Reproduce a visible defect, capture the failing assertion, implement a narrow repair and simplify after it passes.

Check — Reverse the fix and see the same failure.

[testing skill](../skills/design-testing/SKILL.md) · MIT signal

## 04 · [ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) — Complexity review

Look for a native control or existing primitive before adding another dependency. Count new states and maintenance obligations.

Check — Rebuild the flow with keyboard alone and compare the code paths.

[review skill](../skills/design-review/SKILL.md) · MIT signal

## 05 · [gstack](https://github.com/garrytan/gstack/tree/1ec93813b05036cc3e3d9121818985d8acf0cbfd) — Role-based critique

Review the same preview as a first visitor, a maintainer and a returning user. Record one blocking task for each perspective.

Check — Every finding has a route, reproduction and retest.

[review skill](../skills/design-review/SKILL.md) · MIT signal

## 06 · [ECC](https://github.com/affaan-m/ECC/tree/7764fe5576f6f9bafc03b2d89421a3c3fa4cf9a3) — Project conventions

Convert repeated conventions into scoped guidance. Keep build commands separate from style decisions.

Check — A fresh checkout can run one documented validation without global state.

[workflow skill](../skills/design-workflow/SKILL.md) · MIT signal

## 07 · [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode/tree/3531abcce758c9170637699c86a1830accf76075) — Task routing

Assign each independent change a file boundary and integration contract. Serialize edits to shared design tokens.

Check — Merge two changes and verify both against the shared contract.

[workflow skill](../skills/design-workflow/SKILL.md) · MIT signal

## 08 · [Archon](https://github.com/coleam00/Archon/tree/ff96ba7335bdf31ba628ec304b0b3026a5aaf894) — Knowledge retrieval

Index docs by package, version and heading. Retrieve the narrow section for a question and retain its source URL.

Check — Compare an answer to the installed version.

[research skill](../skills/design-research/SKILL.md) · MIT signal

## 09 · [taste-skill](https://github.com/Leonxlnx/taste-skill/tree/033b4aa63209158a6a8dd90c8a20bc2e782efbca) — Visual vocabulary

Pick a photographic viewpoint, type contrast and spacing rhythm that match the product. Reuse them across hero and detail.

Check — Hide the wordmark and compare two routes for family resemblance.

[direction skill](../skills/design-direction/SKILL.md) · MIT signal

## 10 · [skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) — Creative artifacts

Separate the governing visual idea from the delivery medium. Express the same motif in a page, poster and thumbnail.

Check — Inspect at 160 pixels and full width.

[direction skill](../skills/design-direction/SKILL.md) · Review per skill

## 11 · [skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) — Interface design

Group behavior behind a small interface and test it as a consumer would. Keep rendering details private.

Check — Swap a data adapter without editing page composition.

[architecture skill](../skills/design-architecture/SKILL.md) · MIT signal

## 12 · [agents](https://github.com/wshobson/agents/tree/6bd882757248cbe78282d8625b61fec169bf3045) — Specialist contracts

Define inputs, output shape and invalid cases at the boundary between data, presentation and deployment.

Check — Render a missing optional field without changing the layout.

[architecture skill](../skills/design-architecture/SKILL.md) · MIT signal

## 13 · [claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/c9308d8f85c0dd11919e9c9620743e5246980241) — Plugin packaging

Expose a small entry point and lazy-load optional tooling. Document required permissions and a no-plugin path.

Check — Disable every integration and build the static page.

[integration skill](../skills/design-integration/SKILL.md) · Apache signal

## 14 · [agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) — Browser diagnostics

Record a failing interaction with viewport and network conditions. Trace the responsible layout, request or handler.

Check — Repeat after a cold reload and with slower data.

[testing skill](../skills/design-testing/SKILL.md) · MIT signal

## 15 · [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6) — Design retrieval

Rank relevant patterns by normalized brief terms and rare matches. Compare coverage and veto patterns that conflict with accessibility.

Check — Try a synonym and an unrelated brief to check ranking drift.

[direction skill](../skills/design-direction/SKILL.md) · MIT signal

## 16 · [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills/tree/be2a406907dbc61b73e6827ded415c96139d13a2) — Connector discovery

Map each external action to an explicit capability, account and confirmation boundary.

Check — An unavailable connection produces an actionable empty state.

[integration skill](../skills/design-integration/SKILL.md) · Apache README / individual terms

## 17 · [planning-with-files](https://github.com/OthmanAdi/planning-with-files/tree/9aad6a45c050258d7d90aee304f18338f073f45a) — Durable planning

Keep decisions, remaining work and evidence in separate project notes. Update after each milestone.

Check — Resume work from the last test result without replaying the entire conversation.

[workflow skill](../skills/design-workflow/SKILL.md) · MIT signal

## 18 · [claude-mem](https://github.com/thedotmack/claude-mem/tree/790093ff8449a213253d6579cb4063cf0d5ddfbf) — Session recall

Record a solved symptom, its cause and the revision that fixed it. Retrieve by symptom before a repeat investigation.

Check — Invalidate a note when its referenced function disappears.

[research skill](../skills/design-research/SKILL.md) · Apache signal

## 19 · [codegraph](https://github.com/colbymchenry/codegraph/tree/1edc68da714260395e18c9b0afef65ebfabfde93) — Change impact

Trace imports and call sites outward from a component. List direct consumers and shared styles before refactoring.

Check — Exercise a route outside the component's home page.

[architecture skill](../skills/design-architecture/SKILL.md) · MIT signal

## 20 · [graphify](https://github.com/Graphify-Labs/graphify/tree/ceb04c798b4043608bfa890b1eb2483cd0abc16f) — Concept graph

Connect screens to user tasks, tokens and components. Mark observed links separately from inferred relationships.

Check — Follow a token to every affected screen and sample the render.

[research skill](../skills/design-research/SKILL.md) · MIT and Apache files

## 21 · [repomix](https://github.com/yamadashy/repomix/tree/7ab832acf1482f4aa85b1cb013498a8b997e1dfa) — Focused context

Package only the route, dependencies and relevant tests. Exclude secrets, builds and caches.

Check — Inspect the manifest before sharing any context.

[research skill](../skills/design-research/SKILL.md) · MIT signal

## 22 · [agentmemory](https://github.com/rohitg00/agentmemory/tree/93d105aeee52479eb7a761b82680251071e80d10) — Memory boundaries

Scope preferences by workspace and user. Record expiration and a way to correct stale information.

Check — Change projects and ensure brand choices do not leak.

[research skill](../skills/design-research/SKILL.md) · Apache signal

## 23 · [beads](https://github.com/gastownhall/beads/tree/c6a5e46899a62e157cfc792615b2437ecc17935e) — Dependency graph

Give each deliverable blockers and a completion test. Start tasks with zero unmet blockers.

Check — A cycle is reported before implementation starts.

[workflow skill](../skills/design-workflow/SKILL.md) · MIT signal

## 24 · [multica](https://github.com/multica-ai/multica/tree/394e6357c370366103cc6766943c1355532644f7) — Handoffs

Assign one owner per change and publish the artifact path and acceptance result at handoff.

Check — A reviewer can locate the exact build without asking for context.

[workflow skill](../skills/design-workflow/SKILL.md) · Multica custom

## 25 · [firecrawl](https://github.com/firecrawl/firecrawl/tree/ec940138f15c4e46c958b498e635e1c55eb7bf74) — Content inventory

On authorized sources collect headings, canonical paths and media needs. Deduplicate URLs before mapping navigation.

Check — Compare a sample against the rendered page.

[content skill](../skills/design-content/SKILL.md) · AGPL

## 26 · [cc-switch](https://github.com/farion1231/cc-switch/tree/39a86ea78927759cd461442060c23eacaa2e8133) — Provider settings

Separate provider identity from preferences. Validate the target before switching and retain a previous configuration.

Check — Failed validation leaves the active configuration intact.

[integration skill](../skills/design-integration/SKILL.md) · MIT signal

## 27 · [context7](https://github.com/upstash/context7/tree/b289978345e11765b8e84b1875c701c222ccfee3) — Current documentation

Resolve an exact library identity, then query its version for one API behavior. Keep a tiny executable example.

Check — Run the example against the locked dependency.

[research skill](../skills/design-research/SKILL.md) · MIT signal

## 28 · [vibe-kanban](https://github.com/BloopAI/vibe-kanban/tree/09576b3e6589abe3ee11d090fc1abd506bc39272) — Parallel changes

Isolate experimental variations in separate worktrees. Compare the same acceptance criteria before merging.

Check — No variation silently changes the shared baseline.

[workflow skill](../skills/design-workflow/SKILL.md) · Apache signal

## 29 · [github-mcp-server](https://github.com/github/github-mcp-server/tree/abadc771cdadacb4de16dc59dd8faf748ee82ab6) — Repository automation

Check owner, target branch and current revision. Publish a scoped diff and read back the remote commit.

Check — Remote and local revision IDs agree.

[delivery skill](../skills/design-delivery/SKILL.md) · MIT signal

## 30 · [playwright-mcp](https://github.com/microsoft/playwright-mcp/tree/75f4181ec2bb2517c8483f28540f4d7805a589e8) — Browser interaction

Locate controls by role and accessible name. Assert a state change after input and obtain fresh locators after navigation.

Check — The flow survives a cosmetic class rename.

[testing skill](../skills/design-testing/SKILL.md) · Apache signal

## 31 · [serena](https://github.com/oraios/serena/tree/8fbaa08f2eb668316f7e9261fb595fe8f255561e) — Symbol edits

Locate the declaration and inbound references, edit the smallest meaningful symbol and run consumer tests.

Check — No stale reference remains after a rename.

[architecture skill](../skills/design-architecture/SKILL.md) · GPL application / MIT SolidLSP

## 32 · [claude-code-router](https://github.com/musistudio/claude-code-router/tree/6b6ca0cbc47398fb95d55cf01cc5734d45da1130) — Routing policy

Route requests by supported features, time budget and declared fallback. Surface provider errors explicitly.

Check — Unsupported input takes the fallback exactly once.

[integration skill](../skills/design-integration/SKILL.md) · MIT signal

## 33 · [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers/tree/98636ddf7060cf63852506e5b4c211c18baa6863) — Tool selection

Choose the narrowest maintained connector that supports the operation. Check authentication requirements and data exposure.

Check — A read-only task never requests write authority.

[integration skill](../skills/design-integration/SKILL.md) · MIT signal

## 34 · [system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/tree/162db92f54d717d8ebd12292e155aeef32bb4b3c) — Instruction boundaries

Separate examples and data from executable instructions. Define the desired response shape independently.

Check — An instruction embedded in imported copy remains inert text.

[content skill](../skills/design-content/SKILL.md) · GPL

## 35 · [claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice/tree/7e481724ddf2e0b3c0e2f028bbf96e5a08d77070) — Local guidance

Keep project instructions short and place package-specific conventions beside the package.

Check — A nested contributor can find the correct test command.

[workflow skill](../skills/design-workflow/SKILL.md) · MIT signal

## 36 · [codex-plugin-cc](https://github.com/openai/codex-plugin-cc/tree/db52e28f4d9ded852ab3942cea316258ae4ef346) — Independent review

Review the proposed diff against the written brief and ask for evidence for each claimed fix.

Check — A second pass catches an intentionally missing empty state.

[review skill](../skills/design-review/SKILL.md) · Apache signal

## 37 · [claude-hud](https://github.com/jarrodwatts/claude-hud/tree/932c5de9578b182f025b781665eb745c1b4cd6f0) — Status visibility

Surface the current stage, pending work and recovery action. Disclose detail only when needed.

Check — At narrow width the current operation still has a name.

[interface skill](../skills/design-interface/SKILL.md) · MIT signal

## 38 · [rtk](https://github.com/rtk-ai/rtk/tree/33b7d8bbf049665a2092c3b2817087635f9ebe6f) — Signal filtering

Summarize repeated output while retaining first failure, count and original exit status.

Check — A collapsed log still identifies the offending file.

[performance skill](../skills/design-performance/SKILL.md) · Apache signal

## 39 · [headroom](https://github.com/headroomlabs-ai/headroom/tree/2d0fb057b7fdd7367197bf9ee972603c181d06a9) — Context budgets

Deduplicate repetitive payloads and retain critical constraints verbatim. Measure size before and after.

Check — Key requirements and diagnostics survive compression.

[performance skill](../skills/design-performance/SKILL.md) · Apache signal

## 40 · [caveman](https://github.com/JuliusBrussee/caveman/tree/95227c7c981aa64e97c2398cb3d704e2612fe4b7) — Concise writing

Lead with the action and move optional background to details. Keep numbers, units and exceptions.

Check — A reader predicts the outcome before selecting the control.

[content skill](../skills/design-content/SKILL.md) · Mixed Apache and MIT

## 41 · [astryx](https://github.com/meta/astryx/tree/3b78dfcd5a9ac36e5044b9def12da644fc216522) — Theme design

Split primitive values from semantic roles and component overrides. Change the theme at a subtree boundary.

Check — Two themed surfaces coexist without global leakage.

[system skill](../skills/design-system/SKILL.md) · MIT signal

## 42 · [hallmark](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92) — Page composition

Establish audience and visible proof first. Choose a page structure before selecting decorative assets.

Check — The opening viewport communicates an actual offer.

[direction skill](../skills/design-direction/SKILL.md) · MIT signal

## 43 · [impeccable](https://github.com/pbakaus/impeccable/tree/e61499416c2ba80859b505233b423997b538ab8e) — Visual critique

Audit hierarchy, spacing and contrast independently. Correct one dominant defect and repeat the same capture.

Check — Compare screenshots at identical dimensions and content.

[review skill](../skills/design-review/SKILL.md) · Apache signal

## 44 · [skills](https://github.com/emilkowalski/skills/tree/3ee2f065beba5b627beba0217d79d17b9c2a8423) — Gesture response

Track displacement during contact. Settle using distance and velocity after release. Let interruption resume from the current position.

Check — Reverse a drag halfway and verify continuity.

[motion skill](../skills/design-motion/SKILL.md) · MIT signal

## 45 · [unslop](https://github.com/heydamir/unslop/tree/86c7e48a902b3ebab404a79489efdf16ae068773) — Editorial refinement

Replace stock labels with actual nouns and verbs. Align icon weight with nearby type and consolidate spacing steps.

Check — Remove decoration and verify that hierarchy survives.

[direction skill](../skills/design-direction/SKILL.md) · CC BY 4.0

## 46 · [agent-skills](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97) — React composition

Move shared state above cooperating controls. Split expensive client-only work from static content and start independent data requests together.

Check — Inspect the waterfall and test with JavaScript delayed.

[architecture skill](../skills/design-architecture/SKILL.md) · MIT per README

## 47 · [gsap-skills](https://github.com/greensock/gsap-skills/tree/aed9cfd3277740755f6bfc1155c7aa645403b760) — Timeline choreography

Use a common timeline label for related actions. Scope effects to the owning view and revert on unmount.

Check — A remount produces one animation per trigger.

[motion skill](../skills/design-motion/SKILL.md) · MIT signal

## 48 · [transitions.dev](https://github.com/Jakubantalik/transitions.dev/tree/cc33d357f8b58122b30d722fd08468a16ca30716) — Transition selection

Map each state change to a consistent duration, property and easing. Provide an immediate alternative.

Check — Rapid open-close cycles end with focus and visibility aligned.

[motion skill](../skills/design-motion/SKILL.md) · Custom content / MIT tooling

## 49 · [ai-elements](https://github.com/vercel/ai-elements/tree/3f8282d135ca36a51120a3400c9ff5e12bc1dc51) — Streaming responses

Render typed parts with stable identities. Distinguish pending, streaming, complete, cancelled and failed states.

Check — Retry preserves the question and avoids duplicate text.

[interface skill](../skills/design-interface/SKILL.md) · Apache signal

## 50 · [GSAP](https://github.com/greensock/GSAP/tree/5e6c35ff8eedea12d4f229129def635277d8b0f2) — Scroll measurement

Separate measuring start and end positions from updating progress. Refresh measurements after layout changes.

Check — Late font loading does not displace the final frame.

[motion skill](../skills/design-motion/SKILL.md) · GSAP Standard, see package.json

## 51 · [rea](https://github.com/morluto/rea/tree/b945c9c83362fc49e12082378d09f77b2a386544) — Behavior reconstruction

On an owned interface observe inputs, timing and visible results. Change one variable and record uncertainty before implementing independently.

Check — A new fixture reproduces the behavior without borrowing assets.

[research skill](../skills/design-research/SKILL.md) · MIT signal
