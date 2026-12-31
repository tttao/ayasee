## Why

`docs/guides/releasing.md` assumes the remote named `origin` is the GitHub repository
`tttao/ayasee`. Maintainers' clones can point `origin` at another forge, with GitHub under a
different name (for example `github`), so the copy-pasted `git push origin ...`,
`git ls-remote origin ...` and `git pull --ff-only` commands would push or read the wrong remote.

## What Changes

- The release runbook gets a short note before its push commands: run `git remote -v`, and if the
  GitHub repository is under another name, use that name in place of `origin`. Main must be pulled
  from the GitHub remote.
- The commands themselves are unchanged.

## Capabilities

### New Capabilities

### Modified Capabilities

## Impact

`docs/guides/releasing.md` only. No behaviour, CLI, workflow or spec changes, so no delta spec;
the change is archived with `--skip-specs`.
