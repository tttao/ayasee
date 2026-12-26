## Context

Assessed on 2026-12-26 against Forgejo 17.0.2 (runner 13.2.2, one desktop runner,
`REQUIRE_SIGNIN_VIEW = true`, tailnet-only URL). Evidence is marked: **run** (observed in a run on
this instance), **api** (the instance's `swagger.v1.json`), **docs** (Forgejo documentation),
**untested**.

| Feature ayasee relies on | Forgejo | Evidence | Consequence |
|---|---|---|---|
| `.github/workflows` picked up, `runs-on: ubuntu-latest`, job `needs`/outputs, `concurrency` | works | run, docs | ayasee's lint, policy and secret-scan jobs pass |
| Third-party actions by short name (`checkout`, `setup-uv`) | works, fetched from data.forgejo.org | run | a different source than GitHub: SHA pins still apply |
| `opentofu/setup-opentofu` | missing from data.forgejo.org | run | `ci` integration and tofu test fail (fixed here) |
| `upload-artifact` v4+ / `download-artifact` v4+ | **refused** (`GHESNotSupportedError`) | run | plan files cannot pass between jobs: blocks `iac-pr`, `iac-staged`, `iac-import`, release build. Needs Forgejo's patched v4 or v3 |
| PR comments, issues, collaborator permission | endpoints exist; `Authorization: Bearer` accepted | api, read-only call | `ayasee pr-comment` and `issues` are plausible, untested |
| Ledger branch (`github-branch://`) | writes with `git push`: fine; git data API is read-only | api | paths that POST `git/trees`, `git/commits`, `git/refs` or a pull request through that API need another route |
| Environments, required reviewers, deployment branches, deployments API | **none**; `environment:` is accepted but protects nothing and scopes no secret | api, docs | no `gate_mechanism: environment`; secrets per environment do not exist |
| Run approvals / pending deployments API | **none** | api | the prod gate cannot prove an approval |
| Rulesets, `rules/branches` | **none** (`branch_protections` instead) | api | `doctor` and the workflow gate's checks need a Forgejo reader |
| `permissions:` | **ignored** | docs | jobs do not get the least-privilege token the workflows declare |
| `continue-on-error` at job level | ignored | docs | to audit per workflow |
| OIDC | `enable-openid-connect: true`, not `permissions: id-token`; issuer `<instance>/api/actions` | docs | a tailnet issuer is unreachable by Azure, AWS or GCP: no federation; `identity: secrets` only |
| Code scanning / SARIF upload | **none** | api | `code-scanning: false` (#55) already covers it |
| Cross-repository `uses:` (reusable workflow, actions) | needs a **public** target; anonymous clone here answers 401; the job token cannot read other repositories | docs, one anonymous request | likely fails on this instance until the runner can read `tyr/ayasee`; untested |
| Own-action references `OWNER/ayasee/actions/x@SHA` | a short name resolves to data.forgejo.org | docs | the release pin needs a full forge URL form |
| Pages, build attestations, PyPI trusted publishing | GitHub-only | run (docs workflow), docs | releases stay on GitHub |

Verdict: ayasee's **product** workflows do not run on Forgejo today, and they fail before they can
change anything (unresolvable actions, then artifacts). Making them merely run would be unsafe:
without environments, the approval gate has nothing to stand on.

## Goals / Non-Goals

**Goals:** a green `ci` workflow on Forgejo, with no change to what runs on GitHub beyond how
OpenTofu is installed.

**Non-Goals:** running `iac-*` on Forgejo; releasing from Forgejo; Pages.

## Decisions

- **One install path for OpenTofu on both forges**, the existing verified installer. Rejected: a
  `.forgejo/workflows/ci.yml` copy (Forgejo would then ignore every `.github` workflow, and two
  copies drift); a full `https://github.com/...` action URL (invalid on GitHub, and keeps a
  GitHub dependency).
- **Fix the tests, not the code**, for the 25 failures that come from the runner's forge variables:
  honouring `GITHUB_API_URL` is correct behaviour.

## Later slices (each its own change)

1. Artifacts: choose Forgejo's patched v4 actions, behind a way to pick them that keeps GitHub
   pins unchanged.
2. An explicit refusal: ayasee's gate, apply and `doctor` say "Forgejo has no environments" when
   `FORGEJO_ACTIONS` is set, so no port can pass without a gate by accident.
3. `iac-pr` and drift on Forgejo (`identity: secrets`, no SARIF, PR comments): read-only work, the
   most useful part without a gate. Needs the cross-repository `uses:` probe first.
4. Gated apply: a decision, not a port. Candidate: the workflow gate (`iac-approve`) reading
   Forgejo branch protections and reviews. Needs the maintainer's choice, since it changes a
   safety default (GOVERNANCE.md).

## Risks / Trade-offs

- The installer must get an OpenTofu release checksum per version; Renovate no longer updates the
  version through the action input → keep the version visible in `ci.yml`.
