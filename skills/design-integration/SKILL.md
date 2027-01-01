---
name: design-integration
description: Connect approved services, plugins and external APIs safely.
---
# Integration

## Inputs and plan

List what data leaves the app, the authorized destination, requested operation and minimum permission. Keep keys server-side. Define a useful disconnected mode.

## Implementation exercise

For a stock lookup validate the response shape, cap timeouts, respect Retry-After and retry only safe operations. Bind write requests to an idempotency key when supported. Present a pending receipt and reconcile completion before retrying. Replace real services with fixtures for local review.

## Acceptance

Test missing permission, expired login, rate limiting and duplicate submission. Verify secrets never reach frontend bundles or logs.

### Plugin packaging

Expose a small entry point and lazy-load optional tooling. Document required permissions and a no-plugin path.

Check — Disable every integration and build the static page.

[Related project 13](https://github.com/anthropics/claude-plugins-official/tree/c9308d8f85c0dd11919e9c9620743e5246980241)

### Connector discovery

Map each external action to an explicit capability, account and confirmation boundary.

Check — An unavailable connection produces an actionable empty state.

[Related project 16](https://github.com/ComposioHQ/awesome-claude-skills/tree/be2a406907dbc61b73e6827ded415c96139d13a2)

### Provider settings

Separate provider identity from preferences. Validate the target before switching and retain a previous configuration.

Check — Failed validation leaves the active configuration intact.

[Related project 26](https://github.com/farion1231/cc-switch/tree/39a86ea78927759cd461442060c23eacaa2e8133)

### Routing policy

Route requests by supported features, time budget and declared fallback. Surface provider errors explicitly.

Check — Unsupported input takes the fallback exactly once.

[Related project 32](https://github.com/musistudio/claude-code-router/tree/6b6ca0cbc47398fb95d55cf01cc5734d45da1130)

### Tool selection

Choose the narrowest maintained connector that supports the operation. Check authentication requirements and data exposure.

Check — A read-only task never requests write authority.

[Related project 33](https://github.com/punkpeye/awesome-mcp-servers/tree/98636ddf7060cf63852506e5b4c211c18baa6863)
