# Roadmap

cultivars-data is the optional data layer of [cultivars](https://github.com/nikhilxsunder/cultivars). It does two things, in this order: it re-exports the clients that reach public data providers, and it will add a provider-neutral way to turn their output into the aligned panel a model takes. This file states what each release has to contain and what this repository still needs before the first one. Releases are gated on exit criteria, not dates.

Last updated: 2026-11-28

## Status

| Release                 | Content                                                                | State       |
| ----------------------- | ---------------------------------------------------------------------- | ----------- |
| 0.0.1                   | A package that builds, installs and re-exports `fedfred` as `economic` | In progress |
| Later `0.0.x` releases  | More providers: `edgar-sec` as `financial`, then `toros`               | Planned     |
| First connector release | A provider-neutral fetch that returns an aligned panel                 | Planned     |
| 1.0.0                   | Stable                                                                 | Planned     |

Nothing has been released. There is no `cultivars-data` project on PyPI as of the date above.

## Principles

1. **Clients stay independent projects.** `fedfred`, `edgar-sec` and `toros` have their own repositories, documentation and release cycles. This package re-exports them. It does not fork them, vendor them or re-document their APIs.
2. **No HTTP of its own.** Every request to a provider goes through that provider's client. Rate limiting, retries, caching policy and credentials are the client's responsibility and are fixed there.
3. **Optional for cultivars.** cultivars installs, imports and runs without this package.
4. **The dependency runs one way.** This package imports nothing from `cultivars`. What it hands over is an array and a tuple of names.
5. **Nothing happens at import.** No request, no file access and no credential lookup until a caller asks for data.
6. **The provider's terms come first.** A feature that a provider's terms of use do not allow is not built, however convenient it would be.
7. **Criteria, not dates.**

## For 0.0.1: a package that builds

The repository was published on 2026-11-28 from a copy of the cultivars repository, reduced to the `cultivars.data` module. The copy moved one file of code. The work for 0.0.1 is making the repository around it true.

**Packaging.**

- The package directory is `src/cultivars-data`. A hyphen is not valid in an import name, so the directory is renamed `src/cultivars_data`.
- In `pyproject.toml`, `[tool.hatch.version]` and the wheel's `packages` point at `src/cultivars`. Both are repointed.
- `dependencies` lists `cultivars-engine==0.0.3` and `ns-sdn`, which this package does not import, and omits `fedfred`, which it does. The list becomes what the code imports, with a lower bound on `fedfred`.
- `description`, `keywords` and `[project.urls]` are cultivars'.
- The `docs` and `notebooks` dependency groups carry cultivars' gallery stack, `types` carries `scipy-stubs`, and the ruff configuration names `examples/plot_*.py` and a local `_fred` module. None of those files are in this repository.
- `uv.lock` is cultivars' lock file: 233 packages, including `torch`. It is regenerated.

**Source.**

- `__about__.py` carries cultivars' title, description, repository and documentation URLs.
- The module docstring of `__init__.py` describes `cultivars.data`, uses Sphinx roles that resolve only inside cultivars' documentation, and says the package "pins a version" of the client, which it does not yet do.
- Both files open with a `# filepath: /src/cultivars/...` comment.

**Repository.**

- The nine workflows copied from cultivars are disabled under `.github/workflows.off`. Each is repointed to this package or removed. The set that remains gates pull requests: `ruff`, `mypy`, and tests on Python 3.12 to 3.14.
- The issue chooser links to cultivars' documentation, discussions and security policy. The bug template asks for the cultivars version, and the pull request template asks about cultivars' architecture.
- `CODEOWNERS`, both conda recipes and the three benchmark notebooks are empty files. Each is filled in or deleted.
- `codecov.yml` ignores `docs/**` and `examples/**`, which do not exist here.
- `assets/exported/cultivars_social_preview.png` and its source keep cultivars' file name.

**Tests.** `tests/` is empty. For 0.0.1 the suite is small and runs offline: the re-export is the client module itself, importing the package makes no request, and importing it needs no key.

**Release pipeline.** The first release is published from GitHub Actions through PyPI Trusted Publishing, with attestations, from a signed `v0.0.1` tag. No release of this package is uploaded by hand.

**Exit criteria.** 0.0.1 ships when all of the following hold:

1. `uv build` produces a wheel whose only top-level package is `cultivars_data`.
2. In a clean environment with no key and no network after installation, `python -c "from cultivars_data import economic; assert economic.__name__ == 'fedfred'"` succeeds.
3. The declared runtime dependencies are exactly what the package imports.
4. CI passes lint, type check and tests in this repository.
5. No file in the repository names a cultivars path, URL or version where it means this package.
6. The release was published by the release workflow, with attestations, from a signed tag.

## More providers

- **`financial`: edgar-sec.** The alias is one line. The work is a worked example that takes EDGAR data to an array a time-series model accepts, because filings and company facts do not arrive as a dated panel the way FRED series do. The alias ships with that example, not before it.
- **toros.** Planned as a third provider. Its name in this package and what it serves are stated here once the client has a release beyond its placeholder.

## The connector

The piece with a design of its own. Today every workflow repeats the same steps by hand: resolve a key, fetch several series, coerce them to numbers, align them on one index and drop what is undefined. cultivars' example gallery does this through a helper, `examples/_fred.py`, and that helper is the starting point.

Scope:

- **One call for a named set of series.** A mapping from column name to series identifier, a sample, and per-series options, returning one aligned panel.
- **A record, not a bare frame.** A frozen dataclass that carries the values, the names, the dates and where each column came from (provider, series identifier, units, and vintage where one was requested), with conversion to a NumPy array and to a dataframe.
- **Alignment that is stated, not implied.** Common-sample and ragged-edge alignment are both offered and named, since factor and mixed-frequency models need the second.
- **Real-time vintages.** A panel as it was known on a given date, built on the vintage support the FRED client already has, so that a backtest can be run on the data a forecaster had.
- **Synchronous and asynchronous entry points**, kept strictly separate.
- **cultivars' gallery as the first consumer.** The connector is done when the gallery's helper can be deleted in favor of it.

A constraint that shapes all of it: the [FRED API Terms of Use](https://fred.stlouisfed.org/docs/api/terms_of_use.html) restrict storing, caching and archiving FRED content. The connector therefore keeps no cache on disk and ships no dataset, and the test suite uses synthetic data in place of recorded provider responses.

## The cultivars side

Paired changes in other repositories, listed here because this package's releases wait on them or unblock them:

1. cultivars gains a `data` extra that requires this package, and `cultivars.data` re-exports it on first use.
2. cultivars' top-level `import cultivars` stops importing `cultivars.data`, so that the extra is in fact optional.
3. cultivars-engine drops its unused `fedfred` requirement. This comes after step 1, because cultivars receives `fedfred` only through that requirement today.

## For 1.0.0: stable

- The names this package defines are frozen. From 1.0.0 a breaking change requires a major version.
- A documentation site built from this repository.
- A conda-forge feedstock, submitted after every client it requires is on conda-forge.
- The classifier moves off `Development Status :: 3 - Alpha`.

## Under consideration

Not scheduled. Each needs a decision before it gets a milestone.

- **Required clients or extras.** Requiring every client makes `import cultivars_data` simple and makes every install carry every client's dependencies; `fedfred` alone brings `pandas` and `geopandas`. One extra per provider, with each name resolved on first access, keeps installs small and makes a missing client an error at use, not at import.
- **Exceptions.** A hierarchy of this package's own, or cultivars' classes from `cultivars_engine.exceptions`. The second gives users one set of exceptions to catch and makes the engine a dependency of this package.
- **How cultivars' extra names this package.** A compatible range, because the names here are public, or an exact pin as with the engine.
- **The aliases after the connector exists.** Whether `economic` remains a module alias once there is a provider-neutral call, or becomes a documented escape hatch.

## Not planned

- An HTTP client, rate limiter or retry policy in this package.
- A cache of provider content on disk, or datasets bundled with the distribution.
- Estimation, filtering or seasonal adjustment. Those are models, and models are cultivars'.
- A hard dependency on this package from cultivars.

## How this roadmap changes

The file is revised at each release and whenever the scope of a milestone changes. Proposals go through an issue; see [CONTRIBUTING.md](CONTRIBUTING.md) for what a change that touches cultivars or a client has to include.
