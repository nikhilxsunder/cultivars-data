# Changelog

All notable changes to cultivars-data will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
The package is in its `0.0.x` series: any release may rename or remove a
name, and every such change is listed under Changed or Removed. The
re-exported clients are separate projects with changelogs of their own;
an entry here records a change in which client versions this package
requires, not what changed inside a client.

## [Unreleased]

## [0.0.1] - 2026-11-28

Pinned by cultivars 1.0.0a7.

First release. The distribution was built with `uv build` and uploaded to
PyPI by the maintainer with an API token, so its files carry no
attestations. The release workflow was not used: it is parked under
`.github/workflows.off` until PyPI Trusted Publishing is configured for
this repository.

### Added

- `cultivars_data.economic`, the `fedfred` client for FRED, ALFRED and the
  GeoFRED maps, re-exported as a module. `cultivars_data.economic` is the
  `fedfred` module itself, not a wrapper. This is `cultivars.data` as it
  stood in cultivars 1.0.0a6, moved to a distribution of its own with the
  import name `cultivars_data`.
- `fedfred`, `edgar-sec` and `toros` as requirements. `edgar-sec` and
  `toros` are installed with the package and are not re-exported yet;
  import them as `edgar_sec` and `toros`.
- `README.md`, `ROADMAP.md`, `CONTRIBUTING.md`, `SECURITY.md`,
  `ACCESSIBILITY.md`, `AUTHORS.md`, `CODE_OF_CONDUCT.md`, `DCO.md` and
  `CITATION.cff`.
- Logo and banner artwork under `assets/`, with a banner variant for dark
  backgrounds.
- `tests/test_package.py`: the re-export is the client module, the
  metadata names this package, and a fresh interpreter imports the
  package with sockets refused and no API key set.
- Lint, test, analysis and security workflows repointed from cultivars
  to this package.

[Unreleased]: https://github.com/nikhilxsunder/cultivars-data/compare/v0.0.1...HEAD
[0.0.1]: https://github.com/nikhilxsunder/cultivars-data/releases/tag/v0.0.1
