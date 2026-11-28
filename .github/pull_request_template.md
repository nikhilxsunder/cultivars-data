## Summary

<!-- Describe what this PR does and why. -->

## Related Issues / Discussions

<!-- e.g. Closes #123, Related to #456 -->

## Type of Change

- [ ] Bug fix
- [ ] New re-export or provider
- [ ] Connector feature (fetching, alignment, vintages, the panel record)
- [ ] Change to which client versions are required
- [ ] Documentation update
- [ ] Refactor / internal change
- [ ] CI / tooling / packaging

## Public API Impact

- [ ] No public API changes
- [ ] Adds a public name (re-export, function, class, argument, or field)
- [ ] Changes an existing public name
- [ ] Removes or deprecates a public name

If there **are** API changes, describe them clearly (including any breaking changes):

<!-- e.g. "edgar-sec is re-exported as cultivars_data.financial" -->

## Design Rules

<!-- The rules in CONTRIBUTING.md under "Design Rules". Tick what applies. -->

- [ ] Clients are re-exported, not wrapped, subclassed or re-documented
- [ ] No HTTP in this package: every request to a provider goes through its client
- [ ] Importing `cultivars_data` makes no request, reads no file and looks up no credential
- [ ] No key is read, stored, logged or echoed by this package
- [ ] Nothing is imported from `cultivars`
- [ ] Nothing is persisted: no cache on disk, no bundled or recorded provider data
- [ ] MIT header present on any new `.py` file
- [ ] N/A: this PR does not touch library code

## How to Test

<!-- Provide concrete steps / commands for reviewers. -->

```bash
# Full suite, offline and with no API key set
uv run pytest tests --doctest-modules src

# Coverage
uv run pytest tests --cov=src/cultivars_data --cov-report=term-missing
```

<!-- If you also checked the change against a live provider, say so here, with the client version. -->

## Checklist

- [ ] Tests added/updated and pass locally with no network and no API key
- [ ] Fixtures are synthetic; no recorded provider response is committed
- [ ] `uv run mypy src`, `uv run ruff check src` and `uv run ruff format --check src` all pass
- [ ] Docstrings updated (Google style) if behavior or API changed
- [ ] `CHANGELOG` updated if relevant
- [ ] Paired cultivars pull request linked if a name cultivars' examples or documentation use changed
- [ ] Commits are signed off (DCO: `git commit -s`)
- [ ] No API key in the diff, the description or any pasted output
- [ ] No unexpected changes to generated files (cache, lockfile churn, etc.)

## Additional Context

<!-- Anything reviewers should know: provider terms that bear on the change, known limitations, follow-up work. -->
