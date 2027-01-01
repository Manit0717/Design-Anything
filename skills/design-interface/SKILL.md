---
name: design-interface
description: Implement resilient forms, dashboards, AI responses and asynchronous state.
---
# Interface

## Inputs and plan

Draw a state table with events and permitted exits. Decide which state owns focus and whether previous data remains visible.

## Implementation exercise

For typeahead, allocate a sequence number for each request, abort the old request and compare the completion number before committing. During refresh keep valid rows visible. For streaming output preserve part IDs and announce completion once. Show a retry that reuses the submitted value. Keep destructive actions separated from navigation.

## Acceptance

Deliver a working control. Delay the first response until the second arrives, disconnect midstream and retry. Confirm data, caret and scroll position survive.

### Status visibility

Surface the current stage, pending work and recovery action. Disclose detail only when needed.

Check — At narrow width the current operation still has a name.

[Related project 37](https://github.com/jarrodwatts/claude-hud/tree/932c5de9578b182f025b781665eb745c1b4cd6f0)

### Streaming responses

Render typed parts with stable identities. Distinguish pending, streaming, complete, cancelled and failed states.

Check — Retry preserves the question and avoids duplicate text.

[Related project 49](https://github.com/vercel/ai-elements/tree/3f8282d135ca36a51120a3400c9ff5e12bc1dc51)
