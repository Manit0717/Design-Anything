---
name: design-architecture
description: Plan component boundaries, server rendering and data dependencies.
---
# Architecture

## Inputs and plan

Trace the entry route to each data fetch and to each mutation. Label who owns the data and who only reads it. Separate state shared across views from transient interaction.

## Implementation exercise

Start independent reads together. Await each at the nearest rendering boundary. Pass stable serializable values into an interactive island. Keep a cart reducer independent of the mesh renderer. Prefer explicit children or slots over a chain of Boolean modes. Derive totals from canonical items rather than synchronizing a second state.

## Acceptance

Submit a dependency sketch and tests for the public contract. Replace the renderer with a poster and verify the cart still works.

### Interface design

Group behavior behind a small interface and test it as a consumer would. Keep rendering details private.

Check — Swap a data adapter without editing page composition.

[Related project 11](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581)

### Specialist contracts

Define inputs, output shape and invalid cases at the boundary between data, presentation and deployment.

Check — Render a missing optional field without changing the layout.

[Related project 12](https://github.com/wshobson/agents/tree/6bd882757248cbe78282d8625b61fec169bf3045)

### Change impact

Trace imports and call sites outward from a component. List direct consumers and shared styles before refactoring.

Check — Exercise a route outside the component's home page.

[Related project 19](https://github.com/colbymchenry/codegraph/tree/1edc68da714260395e18c9b0afef65ebfabfde93)

### Symbol edits

Locate the declaration and inbound references, edit the smallest meaningful symbol and run consumer tests.

Check — No stale reference remains after a rename.

[Related project 31](https://github.com/oraios/serena/tree/8fbaa08f2eb668316f7e9261fb595fe8f255561e)

### React composition

Move shared state above cooperating controls. Split expensive client-only work from static content and start independent data requests together.

Check — Inspect the waterfall and test with JavaScript delayed.

[Related project 46](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97)
