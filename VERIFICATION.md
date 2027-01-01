# Verification by source

The table records a specific scope for each upstream project. A check of a local alternative does not certify an upstream application. Startup, discovery and service transactions are different checks. The pack does not implement complete upstream feature sets.

## Reproduce

From the repository root, with Python 3.10+, Playwright and Chromium installed, run the following.

    python3 tools/test_pack.py
    python3 tools/test_engine.py

The second suite includes 20 tests. It installs into a disposable project and runs the generated prototype at three widths. The browser serves generated assets through an intercepted test origin. No public deployment is required.

Additional checks require the original trusted snapshots and optional local tool installations. Run only against reviewed sources. These scripts do not provision accounts. Integration tests invoke external processes with an isolated working directory and a restricted environment. Some CLIs may contact public endpoints.

    python3 tools/audit_sources.py /path/to/Toolkit-Copy
    python3 tools/integrations.py /path/to/cloud-toolkit

Local results included 51 matching checkout revisions, 4,154 matching guide hashes and 1,297 matching source locations. The 16 integration probes passed. The GSAP probe expects Toolkit-Copy beside cloud-toolkit. The 24 separate launcher checks only cover help, version or runtime startup. UI UX Pro Max tests ran from its src/ui-ux-pro-max/scripts directory via unittest discovery on test_core*.py (61), test_design_system*.py (80) and test*search*py (24). These counts describe that upstream suite only.

## Boundaries

| # | Source | Technique | Tested behavior or outstanding work |
|---|---|---|---|
| 1 | [learn-claude-code](https://github.com/shareAI-lab/learn-claude-code/tree/448c75bb596917ad196cc1fb7558f459c5c50fdd) | Agent loops | The generator stops on missing inputs. Autonomous tool loops remain external. |
| 2 | [andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2) | Scope control | The sample targets one static landing page. Scope decisions require review. |
| 3 | [superpowers](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | Incremental delivery | Regression suite exercises bad inputs and installed output. No upstream workflow runner. |
| 4 | [ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) | Complexity review | The prototype uses native disclosures. Dependency review is manual. |
| 5 | [gstack](https://github.com/garrytan/gstack/tree/1ec93813b05036cc3e3d9121818985d8acf0cbfd) | Role-based critique | Visual critique is a checklist. No independent reviewer was run. |
| 6 | [ECC](https://github.com/affaan-m/ECC/tree/7764fe5576f6f9bafc03b2d89421a3c3fa4cf9a3) | Project conventions | ECC listed components including Next.js. Hooks and installs were not activated. |
| 7 | [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode/tree/3531abcce758c9170637699c86a1830accf76075) | Task routing | The generator groups independent tasks into parallel stages. No agent orchestration. |
| 8 | [Archon](https://github.com/coleam00/Archon/tree/ff96ba7335bdf31ba628ec304b0b3026a5aaf894) | Knowledge retrieval | SQLite full-text retrieval works locally. Archon startup only. |
| 9 | [taste-skill](https://github.com/Leonxlnx/taste-skill/tree/033b4aa63209158a6a8dd90c8a20bc2e782efbca) | Visual vocabulary | Type scale and theme tokens are generated. Art direction requires visual judgment. |
| 10 | [skills](https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070) | Creative artifacts | The generated sample is HTML and CSS. Document and image workflows excluded. |
| 11 | [skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581) | Interface design | The engine separates input, computation and rendering. No general API generator. |
| 12 | [agents](https://github.com/wshobson/agents/tree/6bd882757248cbe78282d8625b61fec169bf3045) | Specialist contracts | Cycle, missing dependency and input tests cover the sample contract only. |
| 13 | [claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/c9308d8f85c0dd11919e9c9620743e5246980241) | Plugin packaging | A clean project received all 16 skills. External plugins remain disabled. |
| 14 | [agent-skills](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c) | Browser diagnostics | Chromium verified the installed page, keyboard interaction and motion preferences. |
| 15 | [ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6) | Design retrieval | 165 upstream tests, restaurant system generation and the local adapter passed. Other platforms untested. |
| 16 | [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills/tree/be2a406907dbc61b73e6827ded415c96139d13a2) | Connector discovery | Connector selection is guidance. No automatic account provisioning. |
| 17 | [planning-with-files](https://github.com/OthmanAdi/planning-with-files/tree/9aad6a45c050258d7d90aee304f18338f073f45a) | Durable planning | The generator writes tasks, dependency stages and impact to plan.json. No automatic resume. |
| 18 | [claude-mem](https://github.com/thedotmack/claude-mem/tree/790093ff8449a213253d6579cb4063cf0d5ddfbf) | Session recall | The local reference library is searchable. Session capture and persistent memory not connected. |
| 19 | [codegraph](https://github.com/colbymchenry/codegraph/tree/1edc68da714260395e18c9b0afef65ebfabfde93) | Change impact | CodeGraph indexed and found a temporary JavaScript symbol. Engine computes transitive consumers. |
| 20 | [graphify](https://github.com/Graphify-Labs/graphify/tree/ceb04c798b4043608bfa890b1eb2483cd0abc16f) | Concept graph | Graphify MCP listed 13 tools. No full graph construction benchmark. |
| 21 | [repomix](https://github.com/yamadashy/repomix/tree/7ab832acf1482f4aa85b1cb013498a8b997e1dfa) | Focused context | Repomix produced an XML file containing the fixture symbol. No whole-project export. |
| 22 | [agentmemory](https://github.com/rohitg00/agentmemory/tree/93d105aeee52479eb7a761b82680251071e80d10) | Memory boundaries | The local query tool opens a supplied database read-only. Cross-user memory untested. |
| 23 | [beads](https://github.com/gastownhall/beads/tree/c6a5e46899a62e157cfc792615b2437ecc17935e) | Dependency graph | Missing blockers, parallel stages, downstream consumers and cycles tested. No Beads database. |
| 24 | [multica](https://github.com/multica-ai/multica/tree/394e6357c370366103cc6766943c1355532644f7) | Handoffs | The handoff contains a static plan. No Multica team synchronization. |
| 25 | [firecrawl](https://github.com/firecrawl/firecrawl/tree/ec940138f15c4e46c958b498e635e1c55eb7bf74) | Content inventory | URL normalization and fragment deduplication tested. No live Firecrawl requests. |
| 26 | [cc-switch](https://github.com/farion1231/cc-switch/tree/39a86ea78927759cd461442060c23eacaa2e8133) | Provider settings | AppImage runtime responded. No desktop switching or provider writes. |
| 27 | [context7](https://github.com/upstash/context7/tree/b289978345e11765b8e84b1875c701c222ccfee3) | Current documentation | Context7 listed two tools. No live documentation request. |
| 28 | [vibe-kanban](https://github.com/BloopAI/vibe-kanban/tree/09576b3e6589abe3ee11d090fc1abd506bc39272) | Parallel changes | Task staging works. Worktree automation and live Kanban service not tested. |
| 29 | [github-mcp-server](https://github.com/github/github-mcp-server/tree/abadc771cdadacb4de16dc59dd8faf748ee82ab6) | Repository automation | GitHub scope listing works. Publishing uses Git separately. No MCP write test. |
| 30 | [playwright-mcp](https://github.com/microsoft/playwright-mcp/tree/75f4181ec2bb2517c8483f28540f4d7805a589e8) | Browser interaction | Playwright MCP listed 25 tools. Actual rendering used Python Playwright separately. |
| 31 | [serena](https://github.com/oraios/serena/tree/8fbaa08f2eb668316f7e9261fb595fe8f255561e) | Symbol edits | Serena MCP listed three tools. No language-server edits. |
| 32 | [claude-code-router](https://github.com/musistudio/claude-code-router/tree/6b6ca0cbc47398fb95d55cf01cc5734d45da1130) | Routing policy | CLI help only. No provider routing or paid inference. |
| 33 | [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers/tree/98636ddf7060cf63852506e5b4c211c18baa6863) | Tool selection | Connector criteria documented. Catalog servers have not been provisioned. |
| 34 | [system-prompts-and-models-of-ai-tools](https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools/tree/162db92f54d717d8ebd12292e155aeef32bb4b3c) | Instruction boundaries | Input escaping tested. Third-party system prompts excluded. |
| 35 | [claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice/tree/7e481724ddf2e0b3c0e2f028bbf96e5a08d77070) | Local guidance | Local skill links verified after installation. No automatic cross-client synchronization. |
| 36 | [codex-plugin-cc](https://github.com/openai/codex-plugin-cc/tree/db52e28f4d9ded852ab3942cea316258ae4ef346) | Independent review | Automated regression tests run. Independent external review not performed. |
| 37 | [claude-hud](https://github.com/jarrodwatts/claude-hud/tree/932c5de9578b182f025b781665eb745c1b4cd6f0) | Status visibility | Static stages emitted. Live HUD not integrated. |
| 38 | [rtk](https://github.com/rtk-ai/rtk/tree/33b7d8bbf049665a2092c3b2817087635f9ebe6f) | Signal filtering | RTK read a local source fixture. Compression fidelity across commands untested. |
| 39 | [headroom](https://github.com/headroomlabs-ai/headroom/tree/2d0fb057b7fdd7367197bf9ee972603c181d06a9) | Context budgets | Search limits bound result count. Headroom proxy and persistent state not activated. |
| 40 | [caveman](https://github.com/JuliusBrussee/caveman/tree/95227c7c981aa64e97c2398cb3d704e2612fe4b7) | Concise writing | Writing review remains manual. No automated semantic compression. |
| 41 | [astryx](https://github.com/meta/astryx/tree/3b78dfcd5a9ac36e5044b9def12da644fc216522) | Theme design | Astryx returned Button documentation. Token references and cycle detection tested independently. |
| 42 | [hallmark](https://github.com/Nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92) | Page composition | The generator renders an original landing-page composition. No human visual scoring. |
| 43 | [impeccable](https://github.com/pbakaus/impeccable/tree/e61499416c2ba80859b505233b423997b538ab8e) | Visual critique | Impeccable returned its rules and scanned the gallery. It flagged Arial as common. This is a style warning. |
| 44 | [skills](https://github.com/emilkowalski/skills/tree/3ee2f065beba5b627beba0217d79d17b9c2a8423) | Gesture response | Release projection, spring regimes and scroll clamping tested mathematically. Native mobile gestures untested. |
| 45 | [unslop](https://github.com/heydamir/unslop/tree/86c7e48a902b3ebab404a79489efdf16ae068773) | Editorial refinement | Spacing and typography review remains manual. |
| 46 | [agent-skills](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97) | React composition | Dependency stages tested. No general React refactor or hosted deployment. |
| 47 | [gsap-skills](https://github.com/greensock/gsap-skills/tree/aed9cfd3277740755f6bfc1155c7aa645403b760) | Timeline choreography | A GSAP timeline was sampled forward and backward. Framework lifecycle integrations untested. |
| 48 | [transitions.dev](https://github.com/Jakubantalik/transitions.dev/tree/cc33d357f8b58122b30d722fd08468a16ca30716) | Transition selection | The installed CLI listed transitions. No paid transition assets installed. |
| 49 | [ai-elements](https://github.com/vercel/ai-elements/tree/3f8282d135ca36a51120a3400c9ff5e12bc1dc51) | Streaming responses | Framer Motion and Shimmer rendered on the server with Geist assets. No live AI stream. |
| 50 | [GSAP](https://github.com/greensock/GSAP/tree/5e6c35ff8eedea12d4f229129def635277d8b0f2) | Scroll measurement | GSAP timeline positions and a separate normalized scroll function tested. No ScrollTrigger pinning test. |
| 51 | [rea](https://github.com/morluto/rea/tree/b945c9c83362fc49e12082378d09f77b2a386544) | Behavior reconstruction | REA returned a capability inventory. No application reconstruction or native investigation executed. |

## Search bridge

Run `python3 tools/test_search.py /path/to/cloud-toolkit` to check 12 domains and 23 framework catalogs. Initially 20 queries produced empty results. After the labeled lexical fallback and the desktop component/control mapping, all 35 returned nonempty results with the requested catalog ID and consistent counts. This measures retrieval, not human-rated relevance or the ability to build every target platform.
