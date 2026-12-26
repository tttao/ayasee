"""Shared fixtures for the whole test suite."""

import pytest

# The forge a runner exports (GitHub Actions, or Forgejo Actions, which sets the same URLs). ayasee
# honours GITHUB_API_URL and GITHUB_SERVER_URL, so a test that is not about a forge must not
# inherit them: the suite gives the same result on every runner. A test that needs one sets it.
FORGE_VARIABLES = ("GITHUB_SERVER_URL", "GITHUB_API_URL", "GITHUB_ACTIONS", "FORGEJO_ACTIONS")


@pytest.fixture(autouse=True)
def _runner_forge_variables_unset(monkeypatch):
    for name in FORGE_VARIABLES:
        monkeypatch.delenv(name, raising=False)
