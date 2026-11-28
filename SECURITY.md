# Security Policy

cultivars-data is the data layer of [cultivars](https://github.com/nikhilxsunder/cultivars). It shares cultivars' maintainer, reporting route and response process. This file states what is specific to a package whose purpose is to bring network clients and their credentials into a workflow, and it is accurate for the repository as it stands today.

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
- [Verifying a Release](#verifying-a-release)
- [Security Updates and Announcements](#security-updates-and-announcements)

## Current Status

As of 2026-11-28 the only release is 0.0.1, no security advisory has been published for cultivars-data, and the maintainer knows of no vulnerability in its source.

The releases that come from this repository are the ones recorded in its [CHANGELOG](CHANGELOG.md).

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

| Release             | Supported |
| ------------------- | --------- |
| The latest release  | Yes       |
| Every other release | No        |

There are no long-term support branches. A security fix ships in a new release and is not backported.

## Threat Model

What matters about this package is less what its own code does than what installing it brings in.

- **Its own code binds names.** Today the package is one statement that re-exports a client module, `fedfred`. It imports neither of the other two clients. It opens no socket, reads and writes no file, starts no process and reads no environment variable. Its source uses none of `socket`, `urllib`, `subprocess`, `pickle`, `eval` or `exec`.
- **The clients it installs do talk to the network.** `fedfred` sends HTTPS requests to `api.stlouisfed.org` and reads the `FRED_API_KEY` environment variable. Installing this package installs `fedfred`, `edgar-sec` and `toros`, which are all network clients, together with their dependencies (`httpx`, `tenacity`, `cachetools`, `asyncache`, `pandas`, `geopandas`). Whatever is imported runs with the privileges of the importing process.
- **A credential is in play.** A FRED API key identifies an account with the provider. The risk is disclosure: in source control, in logs, in tracebacks and in shared notebooks.
- **What a provider returns is untrusted input.** The client parses it into dataframes. Code in this package that reads those frames, which is the planned connector, treats their shape and contents as unverified.
- **Delivery is the main control.** The package is imported, not sandboxed. A compromised release of it, or of anything it requires, has the user's key within reach. See [Software Delivery](#software-delivery).

## Vulnerability Classes and Mitigations

1. **Key disclosure.** This package does not read, store, log or echo a key; a key passed as an argument goes to the client and nowhere else. The FRED API takes the key as a request parameter, so it is part of every request URL: a traceback, a debug log or a proxy log that shows a URL shows the key. `.env` is git-ignored in this repository. If a key is exposed, revoke it with the provider.
2. **Requests you did not intend.** Importing the package makes no request. A request happens only when a caller invokes a client method.
3. **Malformed provider data.** Checking shape, type and emptiness where a frame enters this package's code, and raising a specific error instead of continuing, is a rule in [CONTRIBUTING.md](CONTRIBUTING.md). It has nothing to apply to until the connector exists.
4. **Resource exhaustion.** A request for many series or a long history is bounded by the client's rate limiting, not by this package. A caller that accepts series lists from an untrusted party must bound them itself.
5. **Dependency vulnerabilities.** The dependency tree is the clients' trees. A Dependabot configuration covers the Python dependencies and the GitHub Actions in this repository, and a dependency-review workflow runs on pull requests.
6. **Build and release supply chain.** See the next two sections for what is and is not in place.

## Security Measures

In place today:

- A Dependabot configuration for Python dependencies and GitHub Actions.
- CodeQL, dependency-review and OpenSSF Scorecard workflows, and a test workflow on Python 3.12 to 3.14. They were enabled on 2026-11-28, with release 0.0.1.
- A test that imports the package in a fresh interpreter with sockets refused and no key set.
- Pre-commit hooks that run `ruff`, `mypy` and a check against large files being added.
- `.env` in `.gitignore`.

Not yet in place:

- **Releases are not built by CI.** The release workflows are repointed to this package and parked under `.github/workflows.off` until PyPI Trusted Publishing and the signing secrets are configured for this repository.
- `bandit` and `pip-audit` run in the `analyze` workflow as advisory steps that do not fail the job.

## Software Delivery

| Channel         | State                                                                                                                                                                                                          |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **PyPI**        | The only distribution channel. All traffic is over TLS. Release 0.0.1 was built and uploaded by the maintainer with an API token and carries **no** [PEP 740](https://peps.python.org/pep-0740/) attestations. |
| **Git tags**    | Release 0.0.1 is tagged `v0.0.1`.                                                                                                                                                                              |
| **conda-forge** | Not published.                                                                                                                                                                                                 |

Planned, and tracked in [ROADMAP.md](ROADMAP.md): publishing exclusively from a GitHub Actions workflow through PyPI Trusted Publishing (OIDC), which removes long-lived upload tokens and attaches build-provenance attestations to every file. This section will be updated when the first release ships that way.

## Verifying a Release

Until attestations exist, the available check is the file hash.

1. **Pin with hashes.** `uv lock` records the SHA-256 of every file it resolves, and `uv sync --locked` refuses a file that does not match. With pip, use a requirements file with `--require-hashes`.
2. **Compare against PyPI.** The SHA-256 of each file is shown under "Download files" on the [project page](https://pypi.org/project/cultivars-data/#files). To compute it locally:

   ```sh
   pip download --no-deps "cultivars-data==0.0.1"
   shasum -a 256 cultivars_data-0.0.1-py3-none-any.whl
   ```

A hash confirms that the file you have is the file PyPI serves. It does not establish which commit or workflow built it; that is what attestations will add.

## Security Updates and Announcements

- GitHub Security Advisories on this repository and on cultivars.
- The `CHANGELOG` of this package.
- For a vulnerability in a client, that client's advisories and changelog.

---

For questions about this policy, contact nsunder724@gmail.com.
