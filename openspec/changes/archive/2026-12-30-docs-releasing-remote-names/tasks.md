## 1. Docs

- [x] 1.1 `docs/guides/releasing.md`: a note before the `git push origin release/...` commands (remote check with `git remote -v`, GitHub remote name, `git pull --ff-only <github-remote> main`); commands otherwise unchanged
- [x] 1.2 Check `tests/` does not read the doc (`grep -rn releasing tests/`), run `uv run pytest -q` if it does, and `scripts/check-links.py` if the repo runs it on docs

## 2. Archive

- [x] 2.1 Validate and archive the change (`openspec validate docs-releasing-remote-names`, then `openspec archive docs-releasing-remote-names -y --skip-specs`)
