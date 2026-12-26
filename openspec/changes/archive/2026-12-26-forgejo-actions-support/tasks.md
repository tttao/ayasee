## 1. Tests

- [x] 1.1 Reproduce: `GITHUB_SERVER_URL=http://forge.test:3000 GITHUB_API_URL=http://forge.test:3000/api/v1 GITHUB_ACTIONS=true FORGEJO_ACTIONS=true uv run pytest -q` shows the failures
- [x] 1.2 Make the suite hermetic (a shared autouse fixture that unsets the forge variables; tests that need one set it themselves); the command of 1.1 passes

## 2. CI

- [x] 2.1 `scripts/install-dev-tools.sh tofu`: pinned versions 1.13.9 and 1.12.6 selectable, SHA-256 verified like the other tools
- [x] 2.2 `.github/workflows/ci.yml`: both `opentofu/setup-opentofu` steps replaced by the installer; `uv run pytest`, `uv run ruff check`, `actionlint` pass

## 3. Docs and archive

- [x] 3.1 CHANGELOG `[Unreleased]` entry
- [x] 3.2 Validate and archive the change
