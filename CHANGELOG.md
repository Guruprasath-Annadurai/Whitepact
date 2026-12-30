# Changelog

All notable changes to WhitePact (`rai-governance-platform` on PyPI).

## 1.2.8 (unreleased)

**Security correction. Upgrade every server that holds more than one organization and requires sign-in.**

- In 0.8.0 to 1.2.6, an ADMIN or OWNER key of one organization could list all organizations. An OWNER key could also create and revoke keys of another organization, change its sign-in rules and delete it. A key now reaches only its own organization; an address that names another one answers 404. The operator's own key is unchanged.
- After the upgrade, look through the keys of each organization and revoke those nobody recognises.

1.2.7 was prepared but not published. Its changes are part of this version:


- README: quickstart showing ALLOW, REQUIRE_APPROVAL and DENY, plus badges.
- New `examples/00_quickstart.py`; `examples/02_ai_passport.py` now writes its output next to the script, so it runs from any folder.
- The source distribution now uses an explicit file allowlist (`src`, `tests`, database migrations, the Python SDK, the release check, licence, README, changelog, security policy and `pyproject.toml`), and `scripts/verify_dist.py` rejects any package that carries other files.
- Package summary rewritten around the authorization layer.
- Contact email updated across the package, SDKs and dashboard.
- Code comments and dashboard copy tidied; links to documents that are not part of this repository removed.
- GitHub Actions workflow that runs the test suite on Python 3.11 and 3.12.
- The `whitepact` command is no longer installed by this package; it now belongs to the `whitepact` package, the open source edition. Use `responsibleai` (or `biasbuster`), which runs the same program. `whitepact-mcp` and `whitepact-mcp-http` are unchanged.

## 1.2.6

Source of the PyPI release `rai-governance-platform` 1.2.6.

Earlier releases (0.6.0 to 1.2.3) are listed on [PyPI](https://pypi.org/project/rai-governance-platform/#history).
