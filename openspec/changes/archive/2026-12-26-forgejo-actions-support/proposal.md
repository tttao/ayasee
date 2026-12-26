## Why

The maintainer's primary forge is now a self-hosted Forgejo; GitHub stays the distribution point
for adopters. Ayasee has never been assessed on Forgejo Actions: its own CI is red there, and
nothing says which parts of the product could work. This change records the assessment (see
design.md) and delivers the first slice: ayasee's own CI runs on Forgejo Actions.

## What Changes

- The test suite no longer depends on the forge variables of the runner that runs it
  (`GITHUB_SERVER_URL`, `GITHUB_API_URL` and friends).
- `ci.yml` installs OpenTofu with `scripts/install-dev-tools.sh` (pinned version, SHA-256
  verified) instead of `opentofu/setup-opentofu`, which Forgejo's default actions server does not
  mirror.

Not in this change: running the reusable `iac-*` workflows on Forgejo. design.md lists what is
missing and in which order.

## Capabilities

### New Capabilities

- `forgejo-support`: what ayasee guarantees on Forgejo Actions.

### Modified Capabilities

## Impact

`.github/workflows/ci.yml`, `scripts/install-dev-tools.sh`, `tests/`. No change to any reusable
workflow, action or CLI behaviour, so no adopter is affected.
