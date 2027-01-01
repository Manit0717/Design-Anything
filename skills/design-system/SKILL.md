---
name: design-system
description: Build design tokens, reusable components and theme contracts.
---
# System

## Inputs and plan

Inventory repeated values and group by purpose. Record typography, spacing, radii, surfaces, borders and focus. Separate the token source from framework bindings.

## Implementation exercise

Start with ink-900 and paper-50. Assign them to text-primary and surface-page. Bind a card to surface-page through a local override. Invert semantic roles only inside a dark feature. For Astryx projects inspect installed StyleX definitions before adding custom CSS. Export the same role names to design docs.

## Acceptance

Deliver a component matrix across theme, size, disabled, focused, error and busy. Verify no color depends on an ancestor outside the documented theme scope.

### Theme design

Split primitive values from semantic roles and component overrides. Change the theme at a subtree boundary.

Check — Two themed surfaces coexist without global leakage.

[Related project 41](https://github.com/meta/astryx/tree/3b78dfcd5a9ac36e5044b9def12da644fc216522)

## Token migration

For CSS variables, publish a temporary alias from the old role to the new role and convert consumers one family at a time. Check computed colors under nested themes. Remove the alias only when source search and runtime inspection both show no remaining consumer. Never alias a role back to a component variable that depends on that role.
