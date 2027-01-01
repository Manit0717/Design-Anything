---
name: design-workflow
description: Coordinate larger design projects, milestones and handoffs.
---
# Workflow

## Inputs and plan

Divide the goal into vertical slices with acceptance checks. Assign an owner and dependencies to each. Choose a small first slice spanning the full path.

## Implementation exercise

For a configurator implement one model and one finish before the catalog. Lock the selection contract, then isolate work on additional meshes and pricing. Maintain a short ledger of decisions, open risks, tests and next recoverable action. Stop and reassess when the same check fails twice.

## Acceptance

Deliver a runnable slice, a revision and a short handoff. A new contributor should be able to reproduce the current state without chat history.

### Agent loops

Separate the next action, tool result and stop condition. Cap retries and preserve a failure example.

Check — A rejected build leaves a useful diagnostic rather than an endless retry.

[Related project 01](https://github.com/shareAI-lab/learn-claude-code/tree/448c75bb596917ad196cc1fb7558f459c5c50fdd)

### Scope control

Write one user outcome and the smallest change that proves it. Challenge speculative configuration with a second concrete use.

Check — Remove the new option and identify the test that actually fails.

[Related project 02](https://github.com/multica-ai/andrej-karpathy-skills/tree/2c606141936f1eeef17fa3043a72095b4765b9c2)

### Project conventions

Convert repeated conventions into scoped guidance. Keep build commands separate from style decisions.

Check — A fresh checkout can run one documented validation without global state.

[Related project 06](https://github.com/affaan-m/ECC/tree/7764fe5576f6f9bafc03b2d89421a3c3fa4cf9a3)

### Task routing

Assign each independent change a file boundary and integration contract. Serialize edits to shared design tokens.

Check — Merge two changes and verify both against the shared contract.

[Related project 07](https://github.com/Yeachan-Heo/oh-my-claudecode/tree/3531abcce758c9170637699c86a1830accf76075)

### Durable planning

Keep decisions, remaining work and evidence in separate project notes. Update after each milestone.

Check — Resume work from the last test result without replaying the entire conversation.

[Related project 17](https://github.com/OthmanAdi/planning-with-files/tree/9aad6a45c050258d7d90aee304f18338f073f45a)

### Dependency graph

Give each deliverable blockers and a completion test. Start tasks with zero unmet blockers.

Check — A cycle is reported before implementation starts.

[Related project 23](https://github.com/gastownhall/beads/tree/c6a5e46899a62e157cfc792615b2437ecc17935e)

### Handoffs

Assign one owner per change and publish the artifact path and acceptance result at handoff.

Check — A reviewer can locate the exact build without asking for context.

[Related project 24](https://github.com/multica-ai/multica/tree/394e6357c370366103cc6766943c1355532644f7)

### Parallel changes

Isolate experimental variations in separate worktrees. Compare the same acceptance criteria before merging.

Check — No variation silently changes the shared baseline.

[Related project 28](https://github.com/BloopAI/vibe-kanban/tree/09576b3e6589abe3ee11d090fc1abd506bc39272)

### Local guidance

Keep project instructions short and place package-specific conventions beside the package.

Check — A nested contributor can find the correct test command.

[Related project 35](https://github.com/shanraisshan/claude-code-best-practice/tree/7e481724ddf2e0b3c0e2f028bbf96e5a08d77070)
