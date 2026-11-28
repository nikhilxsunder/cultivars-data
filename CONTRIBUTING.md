# Contributing to cultivars-data

cultivars-data is the data layer of [cultivars](https://github.com/nikhilxsunder/cultivars). It sits between two kinds of project it does not own: the client libraries that talk to data providers, and the models that consume what they return. Most changes proposed here turn out to belong in one of those, so this file starts with where a change goes.

Conventions shared with cultivars (docstring style, typing, error handling) are restated briefly so this file stands alone.

## Table of Contents

- [Where a Change Belongs](#where-a-change-belongs)
- [Development Setup](#development-setup)
- [Design Rules](#design-rules)
- [Coding Standards](#coding-standards)
- [Static Analysis](#static-analysis)
- [Testing](#testing)
  - [Current State](#current-state)
  - [Tests and the Network](#tests-and-the-network)
  - [What a New Test Should Look Like](#what-a-new-test-should-look-like)
- [Credentials and Provider Terms](#credentials-and-provider-terms)
- [Changes That Touch cultivars or a Client](#changes-that-touch-cultivars-or-a-client)
- [Submitting Code Changes](#submitting-code-changes)
- [Pull Request Process](#pull-request-process)
- [Continuous Integration](#continuous-integration)
- [Documentation](#documentation)
- [Release Process](#release-process)
- [License](#license)
- [Security Vulnerability Reporting](#security-vulnerability-reporting)
- [Code of Conduct](#code-of-conduct)
- [Governance Model](#governance-model)
- [Contact](#contact)

## Where a Change Belongs

| The change                                                                                         | Repository                                                                                                                                                                       |
| -------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A request, endpoint, parameter, rate limit, retry, cache or returned object of a provider's client | The client: [fedfred](https://github.com/nikhilxsunder/fedfred), [edgar-sec](https://github.com/nikhilxsunder/edgar-sec) or [toros](https://github.com/edgar-sec-dev-team/toros) |
| Which clients are re-exported and under what name                                                  | cultivars-data                                                                                                                                                                   |
| Fetching several series in one call, aligning them, carrying vintages, the panel record            | cultivars-data                                                                                                                                                                   |
| A transformation that is a modelling choice: filtering, seasonal adjustment, detrending            | [cultivars](https://github.com/nikhilxsunder/cultivars)                                                                                                                          |
| How a model reads names, dates or frequency from what it is given                                  | cultivars                                                                                                                                                                        |
| A user-facing problem whose cause you have not located                                             | An issue here. It is moved if the cause turns out to be elsewhere                                                                                                                |

Before opening an issue, search this tracker and the client's. Include the version of this package (`python -c "import importlib.metadata as m; print(m.version('cultivars-data'))"`), the version of the client involved, the Python version, and a minimal snippet. Remove your API key from anything you paste, including request URLs in a traceback; see [Credentials and Provider Terms](#credentials-and-provider-terms).

## Development Setup

The project uses [uv](https://docs.astral.sh/uv/).

1. **Prerequisites.** Python 3.12 or later, `uv`, Git. `.python-version` pins the interpreter the maintainer develops on (3.14); the package supports 3.12 upward, so do not use syntax or standard-library features newer than 3.12.

2. **Clone and sync.**

   ```bash
   git clone https://github.com/nikhilxsunder/cultivars-data.git
   cd cultivars-data

   uv sync --all-groups
   uv run pre-commit install
   ```

3. **A key, only if you will call a provider.** Nothing in the test suite needs one. To try a client by hand, set `FRED_API_KEY` in your shell or in a `.env` file, which is git-ignored.

The repository items that [ROADMAP.md](ROADMAP.md) lists for the next release are the most useful contributions at this stage.

## Design Rules

These are enforced in review.

1. **A client is re-exported, not wrapped.** `cultivars_data.economic` is the `fedfred` module. Do not subclass a client, shadow one of its functions or copy its signatures into this package. If a client's behavior is wrong, the fix goes to the client.
2. **No HTTP here.** This package does not import `httpx`, `urllib` or `requests`, and does not build a URL. Every request to a provider is a call to that provider's client.
3. **Nothing happens at import.** Importing `cultivars_data` makes no request, reads no file and looks up no credential.
4. **Credentials pass through.** This package does not read, store, log or echo a key. A key in an argument is handed to the client and nothing else.
5. **This package imports nothing from `cultivars`.** What it produces for a model is an array and a tuple of names.
6. **A panel is a record.** What the connector returns is a frozen dataclass with every field annotated and documented, carrying the values and where each column came from. It holds no client and no key.
7. **Synchronous and asynchronous code are separate.** An asynchronous entry point is its own function, not a flag on a synchronous one. It awaits the client's asynchronous interface where the client has one and wraps blocking I/O with `asyncio.to_thread` where it does not.
8. **Nothing is persisted.** No cache on disk and no bundled data. See [Credentials and Provider Terms](#credentials-and-provider-terms) for why.

## Coding Standards

- **Module header.** Every `.py` file begins with the MIT header (copyright 2026 Nikhil Sunder), then the module docstring, then `from __future__ import annotations`.
- **Style.** `ruff format` and `ruff check` with the rule set in `pyproject.toml` (`E`, `F`, `W`, `I`, `B`, `UP`, `SIM`, `RUF`, `ANN`, `D`; line length 100).
- **Types.** Complete annotations on every parameter and return value. Use proper overloads where the return type depends on an argument, and do not weaken `Optional` defaults. The package ships `py.typed`.
- **Docstrings.** Google style on every module, class and function, with a doctest example where it clarifies behavior. Document parameters, return values and every exception raised. An example that needs a key or a network connection is marked `# doctest: +SKIP` and says so in the sentence above it.
- **Validate what a provider returns.** A payload is untrusted input. Check that a key exists before reading it and that a value has the type you expect, and raise a specific exception that names the series, what was expected and what was received. Do not let a bare `KeyError` or `TypeError` from a payload reach the caller.
- **No silent failure.** A series that comes back empty, a date range with no common sample, or a column that is entirely non-numeric is an error with a message, not an empty panel. No bare `except:`.
- **No `assert` for validation.** `python -O` strips assertions.
- **Exceptions.** Which hierarchy this package raises from is not settled; see [ROADMAP.md](ROADMAP.md). Until it is, open an issue before adding an exception class.
- **Dependencies.** A new runtime dependency, including a new client, needs an issue and the maintainer's agreement before a pull request.

## Static Analysis

Run these before opening a pull request.

```bash
uv run ruff check src
uv run ruff format --check src
uv run mypy src
```

The pre-commit hooks run the same checks, plus whitespace and TOML/YAML checks and `prettier` for Markdown and YAML. `assets/` is excluded from the hooks and `*.pxd` is marked binary, because the whitespace hooks corrupt Pixelmator sources.

Any suppressed warning (`# noqa`, `# type: ignore`) carries the specific code and a comment that justifies it.

## Testing

### Current State

- `tests/test_package.py` covers the package surface: the re-export is the client module itself, `__all__` lists exactly the re-exports, the metadata names this package, and a fresh interpreter imports the package with sockets refused and no key set.
- The two source files carry docstring examples. They run offline with `uv run pytest tests --doctest-modules src`, which is the command CI runs; the lines that call a provider are skipped.

### Tests and the Network

1. **The suite runs offline.** No test makes a request to a provider. CI has no key and must not need one.
2. **Stand in for the client, not for HTTP.** Replace the client object or the method you call with a fake that returns a frame you built. This package's code never sees a response body, so there is nothing to gain from mocking the transport.
3. **Fixtures are synthetic.** Build the frames a test needs from made-up numbers with the client's column names and index type. Do not commit a recorded provider response or a saved series, whatever its size.
4. **A live check is manual and opt-in.** If you verified a change against a real provider, say so in the pull request, with the client version. Do not add a test that does it.

### What a New Test Should Look Like

- `tests/` mirrors `src/cultivars_data`.
- Test success and failure paths. Every validation has a test for each exception it raises.
- For the re-exports: the name is the client module itself, importing the package makes no request, and importing it needs no key.
- For the connector: alignment is where the errors are. Test series that start on different dates, different frequencies, gaps inside the sample, an empty intersection, and a series the provider returns as text. Property tests with [Hypothesis](https://hypothesis.readthedocs.io/) suit this: for any set of series, the common-sample panel has no missing value, its dates are in every input, and its columns are in the order asked for.
- Asynchronous entry points are tested with `pytest-asyncio` and must return the same record as their synchronous counterpart on the same fake client.

`pytest`, `pytest-cov`, `pytest-asyncio`, `pytest-mock` and `hypothesis` are in the `test` dependency group.

## Credentials and Provider Terms

**Keys.**

- Never commit a key. `.env` is git-ignored; keep keys there or in your shell.
- The FRED API takes the key as a request parameter, so it is part of the request URL. A traceback, a debug log or a proxy log that shows a URL shows the key. Redact it before pasting anything into an issue or a pull request.
- If a key is exposed, revoke it with the provider. Rewriting Git history does not make a published key safe.

**Terms of use.** Each provider sets terms for its data and its API, and a contribution has to be something those terms allow. For FRED, read the [FRED API Terms of Use](https://fred.stlouisfed.org/docs/api/terms_of_use.html). They restrict storing, caching and archiving FRED content, which is why this package keeps nothing on disk, ships no data and uses synthetic fixtures. A feature that depends on keeping a copy of provider content will not be merged.

## Changes That Touch cultivars or a Client

**Adding or renaming a re-export.** A name here becomes a name users import, and one that cultivars' documentation and examples use. Such a change needs:

1. An issue that states the name, the client and the kind of data, agreed before the pull request.
2. A worked example that takes the client's output to an array a model accepts.
3. A CHANGELOG entry.

**Requiring a newer version of a client.** State in the pull request what the new lower bound is and which change in the client requires it, with a link to the client's changelog. If a client's major release changes something this package's examples use, the examples change in the same pull request.

**A bug in a client.** Report it to the client. A workaround here is accepted only with a link to that report and a comment that says when it can be removed.

**Anything cultivars will see.** cultivars requires this package, and its examples and documentation import from it. Search cultivars for the name (`grep -rn "the_name" ../cultivars/examples ../cultivars/docs`) and open the paired pull request there before this one is merged.

## Submitting Code Changes

1. **Fork and clone** the repository.
2. **Branch from `main`** with a prefixed name: `fix/12-economic-reexport`, `feature/...`, `docs/...`. Including the issue number helps. The repository has one long-lived branch today; if a `dev` branch is introduced, as in cultivars, this file changes with it.
3. **Make focused changes** with clear, logical commits.
4. **Sign off your commits (DCO).** Every commit carries a `Signed-off-by` line certifying that you have the right to contribute the code under the project license:

   ```bash
   git commit -s -m "fix: repoint the test workflow to cultivars_data"
   ```

   This indicates agreement to the [Developer Certificate of Origin](DCO.md). Pull requests with commits that are not signed off will not be merged. Cryptographically signed commits (`-S`) are encouraged in addition.

5. **Open the pull request against `main`.**

## Pull Request Process

1. **Describe the change.** State what changed, why, which issue it addresses, and whether it touches a name cultivars will re-export or the version of a client.
2. **Link the issue** with a closing keyword such as `Closes #12`.
3. **Review.** The maintainer reviews. Expect first feedback within one to two weeks.
4. **Merge.** Approved changes are merged into `main` and ship in the next release. You are credited in the Git history and, for a fix, in the CHANGELOG.

## Continuous Integration

Six workflows run on pull requests and on pushes to `main`:

- `test.yml` runs the tests and the docstring examples on Python 3.12 to 3.14 and uploads coverage. On `main` it also commits a refreshed `TEST_COVERAGE.md`.
- `analyze.yml` runs `ruff`, `mypy`, `bandit` and `pip-audit`. Its steps are advisory and do not fail the job, so run the commands under [Static Analysis](#static-analysis) yourself.
- `reports.yml` writes coverage, lint, type and `bandit` reports.
- `codeql.yml`, `dependency-review.yml` and `scorecards.yml` are the security checks described in [SECURITY.md](SECURITY.md).

The release workflows, `release.yml` and `prerelease.yml`, are parked under `.github/workflows.off` until PyPI Trusted Publishing and the signing secrets are configured for this repository.

## Documentation

- The docstring is the documentation. Write it for a reader who knows what a time series is and does not know this codebase.
- Document what this package adds. Do not restate a client's API; link to the client's documentation.
- Markdown files use ordered heading levels, descriptive link text, and fenced code blocks with a language. `prettier` formats them on commit.
- See [ACCESSIBILITY.md](ACCESSIBILITY.md) for what applies to error messages and docstrings.

## Release Process

Releases are cut by the maintainer. Release 0.0.1 was built with `uv build` and uploaded with `uv publish` and an API token. From the next release the process is:

1. A pull request bumps `__version__` in `src/cultivars_data/__about__.py` and moves the Unreleased entries in `CHANGELOG.md` under the new version and date.
2. The merge commit on `main` is tagged `vX.Y.Z` with a signed tag.
3. The release workflow builds the distribution and publishes it to PyPI through Trusted Publishing, with attestations.
4. A pull request in cultivars updates its requirement if the release calls for it.

Versioning: the package is in `0.0.x`. Until 1.0.0 any release may change any name, and the CHANGELOG says which.

## License

By contributing to cultivars-data, you agree that your contributions will be licensed under the project's [MIT License](LICENSE). Every source file carries the MIT header (copyright 2026 Nikhil Sunder).

## Security Vulnerability Reporting

Do not report security vulnerabilities through public issues. Use "Report a vulnerability" under the repository's Security tab, or email nsunder724@gmail.com. See [SECURITY.md](SECURITY.md).

## Code of Conduct

This project adheres to the [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold it. Report unacceptable behavior to nsunder724@gmail.com.

## Governance Model

cultivars-data follows the same centralized governance as cultivars. The project owner and lead, Nikhil Sunder, has final authority on direction, contributions and dispute resolution.

## Contact

Open an issue on [cultivars-data](https://github.com/nikhilxsunder/cultivars-data/issues) or [cultivars](https://github.com/nikhilxsunder/cultivars/issues), or write to nsunder724@gmail.com.
