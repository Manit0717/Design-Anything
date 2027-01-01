---
name: design-accessibility
description: Audit and repair keyboard access, reading order, contrast and motion sensitivity.
---
# Accessibility

## Inputs and plan

List the user journeys and the information required without color, pointer, animation or sound. Use native controls and landmarks before custom roles.

## Implementation exercise

For a modal remember the opener, name the dialog, place focus at the first meaningful item and make the rest of the page inert. Escape closes and restores focus. For a swatch expose the finish name and selected state. Pair errors with their inputs. Measure text contrast using linearized sRGB luminance and a 0.05 offset. Check the worst image crop, including hover.

## Acceptance

Record keyboard order in both directions, screen reader observations and missing manual checks. At 200 percent zoom ensure focus is visible and no controls disappear.
