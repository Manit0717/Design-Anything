---
name: design-testing
description: Build repeatable browser, regression and interaction tests.
---
# Testing

## Inputs and plan

Write the failure as initial condition, action and observable result. Make the smallest fixture that can reproduce it.

## Implementation exercise

Freeze changing content and wait for fonts. In Playwright select by role and name, use web-first assertions and capture the failed step. Exercise narrow touch, landscape, desktop, reduced motion and unavailable WebGL. Compare pixels after masking only documented nondeterministic areas. Check console exceptions separately.

## Acceptance

Provide a failing example, passing rerun and screenshot paths. Prove the test detects a broken handler by temporarily disabling it in an isolated test fixture.

### Incremental delivery

Reproduce a visible defect, capture the failing assertion, implement a narrow repair and simplify after it passes.

Check — Reverse the fix and see the same failure.

[Related project 03](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195)

### Browser diagnostics

Record a failing interaction with viewport and network conditions. Trace the responsible layout, request or handler.

Check — Repeat after a cold reload and with slower data.

[Related project 14](https://github.com/addyosmani/agent-skills/tree/abeb209c43eb9fff62ab078d48c16d8d11d6257c)

### Browser interaction

Locate controls by role and accessible name. Assert a state change after input and obtain fresh locators after navigation.

Check — The flow survives a cosmetic class rename.

[Related project 30](https://github.com/microsoft/playwright-mcp/tree/75f4181ec2bb2517c8483f28540f4d7805a589e8)
