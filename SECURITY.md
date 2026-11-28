# Security Policy

cultivars-data is the optional data layer of [cultivars](https://github.com/nikhilxsunder/cultivars). It shares cultivars' maintainer, reporting route and response process. This file states what is specific to a package whose purpose is to bring network clients and their credentials into a workflow, and it is accurate for the repository as it stands today.

## Table of Contents

- [Current Status](#current-status)
- [Reporting a Vulnerability](#reporting-a-vulnerability)
- [Response Process](#response-process)
- [Disclosure Policy](#disclosure-policy)
- [Supported Versions](#supported-versions)
- [Threat Model](#threat-model)
- [Vulnerability Classes and Mitigations](#vulnerability-classes-and-mitigations)
- [Security Measures](#security-measures)
- [Software Delivery](#software-delivery)
- [Security Updates and Announcements](#security-updates-and-announcements)

## Current Status

As of 2026-11-28 no release of cultivars-data exists, no security advisory has been published for it, and the maintainer knows of no vulnerability in its source.

**There is no `cultivars-data` project on PyPI yet.** A package under that name that appears before this repository's [CHANGELOG](CHANGELOG.md) records a release does not come from this repository. Do not install it.

## Reporting a Vulnerability

**Do not report security vulnerabilities through public GitHub issues.**

Report through either of:

- **GitHub private vulnerability reporting** (preferred): the "Report a vulnerability" button under the [Security tab](https://github.com/nikhilxsunder/cultivars-data/security) of this repository.
- **Email**: nsunder724@gmail.com

If the vulnerability is in a client (`fedfred`, `edgar-sec`, `toros`) and not in this package, report it to that client's repository. If you are not sure where it lies, report it here and it is routed to the right project.

Please include:

- The type of vulnerability and its impact, including how it could be exploited.
- The affected version of `cultivars-data` and of the client involved.
- The source file and location (tag, branch or commit, or a direct URL).
- Step-by-step instructions to reproduce, and proof-of-concept code if you have it.
- Any configuration needed to reproduce.

Remove API keys from everything you send, including request URLs.

## Response Process

1. **Acknowledgment** within 48 hours.
2. **Verification** of the vulnerability and its impact.
3. **Remediation**: a fix is developed and tested, here and in the client if both are affected.
4. **Disclosure**, coordinated with you once a fix is ready.

## Disclosure Policy

- The aim is a fix within 60 days of verification for any vulnerability of medium or higher severity.
- A fix that requires a newer client reaches users through a release of this package that raises the required version. That release is published before the advisory.
- You are credited in the advisory and the `CHANGELOG` unless you ask otherwise.

## Supported Versions

No version has been released. From the first release:

| Release             | Supported |
| ------------------- | --------- |
| The latest release  | Yes       |
| Every other release | No        |

There are no long-term support branches. A security fix ships in a new release and is not backported.

## Threat Model

What matters about this package is less what its own code does than what installing it brings in.

- **Its own code binds names.** Today the package is one statement that re-exports a client module. It opens no socket, reads and writes no file, starts no process and reads no environment variable. Its source uses none of `socket`, `urllib`, `subprocess`, `pickle`, `eval` or `exec`.
- **The clients it installs do talk to the network.** `fedfred` sends HTTPS requests to `api.stlouisfed.org` and reads the `FRED_API_KEY` environment variable. Installing this package installs that client and its dependencies (`httpx`, `tenacity`, `cachetools`, `asyncache`, `pandas`, `geopandas`), and each of those runs with the privileges of the importing process.
- **A credential is in play.** A FRED API key identifies an account with the provider. The risk is disclosure: in source control, in logs, in tracebacks and in shared notebooks.
- **What a provider returns is untrusted input.** The client parses it into dataframes. Code in this package that reads those frames, which is the planned connector, treats their shape and contents as unverified.
- **Delivery is the main control.** The package is imported, not sandboxed. A compromised release of it, or of anything it requires, has the user's key within reach. See [Software Delivery](#software-delivery).

## Vulnerability Classes and Mitigations

1. **Key disclosure.** This package does not read, store, log or echo a key; a key passed as an argument goes to the client and nowhere else. The FRED API takes the key as a request parameter, so it is part of every request URL: a traceback, a debug log or a proxy log that shows a URL shows the key. `.env` is git-ignored in this repository. If a key is exposed, revoke it with the provider.
2. **Requests you did not intend.** Importing the package makes no request. A request happens only when a caller invokes a client method.
3. **Malformed provider data.** Checking shape, type and emptiness where a frame enters this package's code, and raising a specific error instead of continuing, is a rule in [CONTRIBUTING.md](CONTRIBUTING.md). It has nothing to apply to until the connector exists.
4. **Resource exhaustion.** A request for many series or a long history is bounded by the client's rate limiting, not by this package. A caller that accepts series lists from an untrusted party must bound them itself.
5. **Dependency vulnerabilities.** The dependency tree is the clients' trees. A Dependabot configuration covers the Python dependencies and the GitHub Actions in this repository.
6. **Build and release supply chain.** See the next two sections for what is and is not in place.

## Security Measures

In place today:

- A Dependabot configuration for Python dependencies and GitHub Actions.
- Pre-commit hooks that run `ruff`, `mypy` and a check against large files being added.
- `.env` in `.gitignore`.

Not yet in place:

- **No workflow runs.** The CodeQL, dependency-review, OpenSSF Scorecard, lint and test workflows copied from cultivars are disabled under `.github/workflows.off` until each is repointed to this package.
- **No test suite.** `tests/` is empty.
- `bandit` and `pip-audit` are in the `lint` dependency group but are not run automatically.
- **The lock file is not this package's.** `uv.lock` was copied from cultivars and resolves cultivars' dependencies. It is regenerated as part of the first release.

## Software Delivery

| Channel         | State                                              |
| --------------- | -------------------------------------------------- |
| **PyPI**        | Not published. The project name is not registered. |
| **Git tags**    | None.                                              |
| **conda-forge** | Not published.                                     |

Planned for the first release and every one after it, and tracked in [ROADMAP.md](ROADMAP.md): publishing exclusively from a GitHub Actions workflow through PyPI Trusted Publishing (OIDC), which removes long-lived upload tokens and attaches [PEP 740](https://peps.python.org/pep-0740/) build-provenance attestations to every file, and a signed tag for every release. No release is uploaded by hand. This section is replaced with instructions for verifying a release when the first one ships.

## Security Updates and Announcements

- GitHub Security Advisories on this repository and on cultivars.
- The `CHANGELOG` of this package.
- For a vulnerability in a client, that client's advisories and changelog.

---

For questions about this policy, contact nsunder724@gmail.com.
