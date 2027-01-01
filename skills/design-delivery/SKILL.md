---
name: design-delivery
description: Package, publish and roll back a web project.
---
# Delivery

## Inputs and plan

Confirm the approved account, branch, visibility and release scope. Inspect staged paths and asset permissions. Exclude credentials, user data and local research databases.

## Implementation exercise

Build from a clean checkout. Test relative asset URLs under a subdirectory. Keep the previous working revision tagged. Publish only the intended commits and compare the remote SHA. Separate publishing source from deploying the live site. If smoke checks fail restore the previous deployment and prepare a forward fix.

## Acceptance

Supply links, artifact integrity checks, revision and unresolved deployment requirements. Verify the downloaded package contains the referenced images.

### Repository automation

Check owner, target branch and current revision. Publish a scoped diff and read back the remote commit.

Check — Remote and local revision IDs agree.

[Related project 29](https://github.com/github/github-mcp-server/tree/abadc771cdadacb4de16dc59dd8faf748ee82ab6)
