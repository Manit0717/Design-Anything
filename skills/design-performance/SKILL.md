---
name: design-performance
description: Diagnose web performance, rendering cost and oversized context.
---
# Performance

## Inputs and plan

Collect a cold-load trace and a repeat trace for the same device. Name the limiting resource before changing implementation.

## Implementation exercise

For late LCP break time into server wait, discovery delay, transfer and render delay. Put the hero source in HTML and size responsive candidates. For CLS reserve dimensions for fonts, media and asynchronous controls. For INP split long tasks before the next paint. For GPU cost halve pixel ratio once to separate fill cost from geometry cost. Stop offscreen loops.

## Acceptance

Compare like-for-like traces and report the chosen metric, environment and tradeoff. Separate lab observations from field p75 targets of 2.5s LCP, 200ms INP and 0.1 CLS.

### Signal filtering

Summarize repeated output while retaining first failure, count and original exit status.

Check — A collapsed log still identifies the offending file.

[Related project 38](https://github.com/rtk-ai/rtk/tree/33b7d8bbf049665a2092c3b2817087635f9ebe6f)

### Context budgets

Deduplicate repetitive payloads and retain critical constraints verbatim. Measure size before and after.

Check — Key requirements and diagnostics survive compression.

[Related project 39](https://github.com/headroomlabs-ai/headroom/tree/2d0fb057b7fdd7367197bf9ee972603c181d06a9)
