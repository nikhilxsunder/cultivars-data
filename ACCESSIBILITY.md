# Accessibility

cultivars-data is the optional data layer of [cultivars](https://github.com/nikhilxsunder/cultivars). It has no user interface, draws no figures and renders no reports. What a person reads when using it is almost entirely produced by the clients it re-exports: their error messages, their dataframes and their documentation. This file states what this package is responsible for, what it passes through unchanged, what has not been checked, and how to report a barrier.

This is a statement of current behavior, not a conformance claim. The package has not been through a formal audit against WCAG or any other standard, and no automated accessibility testing runs in CI.

The documentation site, the example gallery, result reports and guidance on plotting belong to cultivars and are covered in [its accessibility statement](https://github.com/nikhilxsunder/cultivars/blob/main/ACCESSIBILITY.md).

## Table of Contents

- [Scope](#scope)
- [What Passes Through From a Client](#what-passes-through-from-a-client)
- [Docstrings and Repository Documents](#docstrings-and-repository-documents)
- [Known Gaps](#known-gaps)
- [Reporting a Barrier](#reporting-a-barrier)
- [Contributing Accessibly](#contributing-accessibly)

## Scope

| Surface                        | Who produces it                                    | Audited                     |
| ------------------------------ | -------------------------------------------------- | --------------------------- |
| Errors raised by a client call | The client (`fedfred` today)                       | Not audited by this project |
| Dataframes a client returns    | The client, rendered by `pandas` or your front end | Not audited by this project |
| The package docstring          | This package                                       | Reviewed by source reading  |
| The Markdown files in the root | This package                                       | Reviewed by source reading  |
| A documentation site           | Not published yet                                  | Not applicable              |

## What Passes Through From a Client

This package adds no message of its own today. When something goes wrong in a call such as `economic.FredAPI()`, the exception, its class and its wording are the client's.

- **Messages are plain text.** One has been read for this statement: with no key configured, `FredAPI()` raises a `RuntimeError` whose message names the three ways to supply one. No color, markup or terminal escape codes are involved.
- **Returned data is a dataframe.** How it reads with a screen reader or a braille display depends on where it is shown. In a notebook, the HTML table exposes headers to assistive technology. In a terminal, the fixed-width print relies on column alignment, which linear readers convey poorly; exporting to CSV, or reading the frame row by row, is usually easier.
- **A barrier in a client is still worth reporting here** if you are not sure where it lies. It is passed on to the client's tracker.

## Docstrings and Repository Documents

- The package's module carries a Google-style docstring, readable as plain text inside Python with `help(cultivars_data)` or an editor hover, without a website.
- The Markdown files in the repository root use ordered heading levels, descriptive link text, tables with header rows, and fenced code blocks with a language.
- The banner image in the README has alternative text. It is decorative; no information is carried by the image alone.
- Status is stated in words. Tables in these files say "Planned" or "Not published", not a color or a symbol.

## Known Gaps

These are accurate as of 2026-11-28.

| #   | Gap                                                                                                                                                  | Effect                                                                                                            |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| 1   | The package docstring was written for `cultivars.data`. It names that module, and its cross-references resolve only inside cultivars' documentation. | Help text that describes a different import path from the one you used, and navigation targets that do not exist. |
| 2   | There is no documentation site for this package.                                                                                                     | The README and the docstring are the only documentation, and neither is searchable or navigable by landmark.      |
| 3   | The badges in the README are images supplied by third-party services, and their alternative text is a short label, not the value the badge displays. | A screen-reader user hears "Ruff" or "DOI" without the status the image shows.                                    |
| 4   | Clients' error messages, dataframes and documentation have not been reviewed by this project.                                                        | Statements above about a client are limited to the one message named.                                             |
| 5   | No assistive-technology testing has been done on any surface.                                                                                        | Everything in this file comes from reading source, not from using a screen reader, magnifier or voice control.    |

## Reporting a Barrier

If something this package produces, or something a client produces through it, is hard or impossible to use with your tools, please report it. Include:

1. What you were trying to do and which output, error or document was involved.
2. The tool or setup you use (screen reader and browser, notebook front end, terminal, magnifier, and so on).
3. What happened and what you expected.

Ways to reach the maintainer:

- Open an issue on [cultivars-data](https://github.com/nikhilxsunder/cultivars-data/issues/new/choose) and add "accessibility" to the title. It is moved to the client or to cultivars if the fix belongs there.
- Email nsunder724@gmail.com if you would rather not file publicly.

A report is acknowledged, with a statement of whether it could be reproduced and what is planned. This is a small, maintainer-led open-source project, so no timeline is promised, but accessibility reports are treated as bugs, not feature requests.

## Contributing Accessibly

For changes that touch messages, records or documents:

- **Error messages.** Write a complete sentence that names the series or argument, the expected form and what was received. Plain text only.
- **Do not replace a client's message with a vaguer one.** If this package catches a client's exception, the new message keeps what the original said and chains it with `raise ... from`.
- **The panel record.** Keep meaning in fields with names, not in position or formatting. Anything a text rendering shows is also reachable as a field and through the dataframe conversion.
- **Warnings.** Use a `UserWarning` subclass so the category can be filtered. Do not `print`.
- **Docstrings.** Finish every section you start, name modules by their real path, and say in words what an example's output shows.
- **Markdown.** Keep heading levels in order, give every image alternative text, and write link text that makes sense out of context.

Pull requests that close any item under [Known Gaps](#known-gaps) are welcome.
