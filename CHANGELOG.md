# Changelog

All notable changes to cultivars-data will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
The package is in its `0.0.x` series: any release may rename or remove a
name, and every such change is listed under Changed or Removed. The
re-exported clients are separate projects with changelogs of their own;
an entry here records a change in which client versions this package
requires, not what changed inside a client.

## [Unreleased]

Nothing has been released. There is no `cultivars-data` project on PyPI yet.

### Added

- The repository, published on 2026-11-28 from a copy of the cultivars
  repository as it stood after cultivars 1.0.0a6 and reduced to the
  `cultivars.data` module.
- `economic`, the `fedfred` client for FRED, ALFRED and the GeoFRED maps,
  re-exported as a module. The source is `cultivars.data` unchanged. The
  package directory is still `src/cultivars-data`, which cannot be
  imported; the rename and the rest of the packaging work are listed in
  `ROADMAP.md`.
- `README.md`, `ROADMAP.md`, `CONTRIBUTING.md`, `SECURITY.md`,
  `ACCESSIBILITY.md`, `AUTHORS.md`, `CODE_OF_CONDUCT.md`, `DCO.md` and
  `CITATION.cff` for this repository.
- Logo and banner artwork under `assets/`, with a banner variant for dark
  backgrounds.

### Changed

- The copied GitHub Actions workflows are disabled under
  `.github/workflows.off` until each is repointed to this package.
