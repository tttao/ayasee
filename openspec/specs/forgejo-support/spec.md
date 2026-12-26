# forgejo-support Specification

## Purpose
What ayasee guarantees on a Forgejo Actions runner: today, only that its own repository checks itself there. The product workflows are not supported on Forgejo.

## Requirements

### Requirement: ayasee's CI runs on Forgejo Actions
The `ci` workflow SHALL use only steps that Forgejo Actions can resolve with its default actions
server, so that a Forgejo copy of the repository checks itself. Tools installed by the workflow
MUST be pinned by version and verified by SHA-256.

#### Scenario: OpenTofu on a Forgejo runner
- **WHEN** the `ci` jobs that need OpenTofu run on Forgejo Actions
- **THEN** OpenTofu is installed by the repository's installer at the pinned version, after its checksum is verified

### Requirement: The test suite ignores the runner's forge
The test suite SHALL give the same result whatever forge URLs the surrounding runner exports.

#### Scenario: A runner on a plain-HTTP forge
- **WHEN** the tests run with `GITHUB_SERVER_URL` and `GITHUB_API_URL` pointing at an `http://` Forgejo instance
- **THEN** they pass as they do with no forge variable set
