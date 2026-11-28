# Roadmap

cultivars-data is the data layer of [cultivars](https://github.com/nikhilxsunder/cultivars). It does two things, in this order: it re-exports the clients that reach public data providers, and it will add a provider-neutral way to turn their output into the aligned panel a model takes. This file states what each release has to contain and what this repository still needs before the first one. Releases are gated on exit criteria, not dates.

Last updated: 2026-11-28

## Status

| Release                 | Content                                                                | State               |
| ----------------------- | ---------------------------------------------------------------------- | ------------------- |
| 0.0.1                   | A package that builds, installs and re-exports `fedfred` as `economic` | Released 2026-11-28 |
| 0.0.2                   | The first release published by the release workflow, with attestations | Planned             |
| Later `0.0.x` releases  | More providers: `edgar-sec` as `financial`, then `toros`               | Planned             |
| First connector release | A provider-neutral fetch that returns an aligned panel                 | Planned             |
| 1.0.0                   | Stable                                                                 | Planned             |

0.0.1 was built and uploaded by the maintainer with an API token. Later releases are published by the release workflow.

## Principles

1. **Clients stay independent projects.** `fedfred`, `edgar-sec` and `toros` have their own repositories, documentation and release cycles. This package re-exports them. It does not fork them, vendor them or re-document their APIs.
2. **No HTTP of its own.** Every request to a provider goes through that provider's client. Rate limiting, retries, caching policy and credentials are the client's responsibility and are fixed there.
3. **Required by cultivars, imported by none of its models.** cultivars installs this package so that data access is one import away. Nothing in cultivars depends on it at run time.
4. **The dependency runs one way.** This package imports nothing from `cultivars`. What it hands over is an array and a tuple of names.
5. **Nothing happens at import.** No request, no file access and no credential lookup until a caller asks for data.
6. **The provider's terms come first.** A feature that a provider's terms of use do not allow is not built, however convenient it would be.
7. **Criteria, not dates.**

## For 0.0.2: a release that CI builds

The repository was published on 2026-11-28 from a copy of the cultivars repository, reduced to the `cultivars.data` module. Release 0.0.1 followed the same day, after a sweep that repointed what the copy carried over: the package directory, the build configuration and metadata, the docstrings and file headers, the dependency groups, the issue and pull request templates, and the lint, test, analysis and security workflows. The copied documentation workflow was removed, since there is no documentation tree to build.

What is left:

- **The release workflows are parked.** `release.yml` and `prerelease.yml` are repointed to this package and sit under `.github/workflows.off`. Enabling them needs a PyPI trusted publisher registered for this repository and the GPG signing secrets the sign-and-release job reads. The conda and feedstock jobs they had in cultivars were removed, because this package has no recipe and no feedstock.
- **Empty placeholders.** `conda-forge/meta.yaml`, `conda-recipe/meta.yaml` and the three notebooks under `benchmarks/` are empty files. Each is filled in when there is something to put in it, or deleted. `TEST_COVERAGE.md` is empty until the test workflow first runs on `main` and writes it.
- **The social preview image.** `assets/exported/cultivars_social_preview.png` and its Pixelmator source are still cultivars' artwork under cultivars' file name.
- **CI has no history yet.** The enabled workflows first ran with the commit that released 0.0.1. Any that fail on the hosted runners are fixed before 0.0.2.

**Exit criteria.** 0.0.2 ships when all of the following hold:

1. CI passes lint, type check, tests and doctests on Python 3.12 to 3.14.
2. A CI job installs the built wheel into a clean environment and, with no key and no network, runs `python -c "from cultivars_data import economic; assert economic.__name__ == 'fedfred'"`.
3. No file in the repository carries cultivars' content or name where it means this package.
4. The release was published by the release workflow, through PyPI Trusted Publishing, with attestations.

## More providers

- **`financial`: edgar-sec.** The client has been a requirement since 0.0.1, and the alias is one line. The work is a worked example that takes EDGAR data to an array a time-series model accepts, because filings and company facts do not arrive as a dated panel the way FRED series do. The alias ships with that example, not before it.
- **toros.** A requirement since 0.0.1 and planned as a third provider. Its name in this package and what it serves are stated here once the client has a release beyond its placeholder.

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

Paired changes in the other repositories, listed here because this package's first release unblocks them:

1. cultivars 1.0.0a7 requires this package and removes its `cultivars.data` module. Users import `cultivars_data` directly.
2. cultivars' examples and documentation fetch FRED data through `cultivars_data.economic`.
3. cultivars-engine 0.0.4 drops its unused `fedfred` requirement, so cultivars receives `fedfred` through this package and no longer through the engine.

## For 1.0.0: stable

- The names this package defines are frozen. From 1.0.0 a breaking change requires a major version.
- A documentation site built from this repository.
- A conda-forge feedstock, submitted after every client it requires is on conda-forge.
- The classifier moves off `Development Status :: 3 - Alpha`.

## Under consideration

Not scheduled. Each needs a decision before it gets a milestone.

- **Required clients or extras.** 0.0.1 requires all three clients and imports one. Requiring every client makes `import cultivars_data` simple and makes every install carry every client's dependencies; `fedfred` alone brings `pandas` and `geopandas`. One extra per provider, with each name resolved on first access, keeps installs small and makes a missing client an error at use, not at import.
- **Exceptions.** A hierarchy of this package's own, or cultivars' classes from `cultivars_engine.exceptions`. The second gives users one set of exceptions to catch and makes the engine a dependency of this package.
- **How cultivars names this package.** An exact pin today (`cultivars-data==0.0.1`), as with the engine. Because the names here are public, a compatible range would also work and would let this package release without a cultivars release.
- **The aliases after the connector exists.** Whether `economic` remains a module alias once there is a provider-neutral call, or becomes a documented escape hatch.

## Not planned

- An HTTP client, rate limiter or retry policy in this package.
- A cache of provider content on disk, or datasets bundled with the distribution.
- Estimation, filtering or seasonal adjustment. Those are models, and models are cultivars'.

## How this roadmap changes

The file is revised at each release and whenever the scope of a milestone changes. Proposals go through an issue; see [CONTRIBUTING.md](CONTRIBUTING.md) for what a change that touches cultivars or a client has to include.
