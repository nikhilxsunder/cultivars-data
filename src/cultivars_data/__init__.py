# filepath: /src/cultivars_data/__init__.py
#
# Copyright (c) 2026 Nikhil Sunder
#
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documentation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to whom the Software is
# furnished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in all
# copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
# SOFTWARE.
r"""Data access for cultivars: provider clients, re-exported under one import.

The models in cultivars take arrays, and the series behind those arrays
come from a small number of public providers whose APIs are worth a
client of their own. This package re-exports those clients under names
that say what kind of data they carry, so that a workflow reads
``from cultivars_data import economic``.

A re-export is the client module itself, not a wrapper.
:mod:`cultivars_data.economic` is `fedfred
<https://nikhilxsunder.github.io/fedfred/>`_, a client for the Federal
Reserve Bank of St. Louis FRED and ALFRED databases: series, releases,
sources, categories, tags, vintage dates and the GeoFRED maps, in
synchronous (:class:`~fedfred.FredAPI`) and asynchronous
(:class:`~fedfred.AsyncAPI`) forms, with pandas, polars and dask
output. The name says the kind of data and does not hide the provider:
every class and function on ``economic`` is fedfred's, documented at
fedfred's site and versioned by fedfred.

Two further clients are installed with this package and are not
re-exported yet: `edgar-sec <https://nikhilxsunder.github.io/edgar-sec/>`_
for SEC EDGAR (``import edgar_sec``) and `toros
<https://github.com/edgar-sec-dev-team/toros>`_ (``import toros``).
Import them directly until they have names here.

Nothing here is estimated or transformed. A client returns dataframes
of observations with their own date index and vintage handling, and a
model takes an array, so a fetched frame is reduced to the columns and
the sample the question needs before it is passed on. That step is the
caller's today.

The providers need credentials, and each client reads its own. The
economic client takes its API key from the ``api_key`` argument, from
:func:`~fedfred.set_api_key` or from the ``FRED_API_KEY`` environment
variable, and raises a ``RuntimeError`` naming all three when none is
set; a free key is issued at
https://fred.stlouisfed.org/docs/api/api_key.html. This package never
reads, stores or logs a key. Importing ``cultivars_data`` imports the
clients and makes no request, so it is safe offline.

Example:
    The re-export is the client module, and importing it needs neither
    a key nor a network connection:

    >>> from cultivars_data import economic
    >>> economic.__name__
    'fedfred'

    Fetching needs both, so the rest is not run as a test. Two FRED
    series are reduced to their common sample and handed over as an
    array with its column names:

    >>> import pandas as pd                                        # doctest: +SKIP
    >>> api = economic.FredAPI()                                   # doctest: +SKIP
    >>> series = {"ip": ("INDPRO", "pch"), "ffr": ("FEDFUNDS", "lin")}
    >>> columns = {
    ...     name: pd.to_numeric(
    ...         api.get_series_observations(
    ...             code, observation_start="1990-01-01", units=units
    ...         )["value"],
    ...         errors="coerce",
    ...     )
    ...     for name, (code, units) in series.items()
    ... }                                                          # doctest: +SKIP
    >>> panel = pd.DataFrame(columns).dropna()                     # doctest: +SKIP
    >>> y, names = panel.to_numpy(), tuple(panel.columns)          # doctest: +SKIP
    >>> names                                                      # doctest: +SKIP
    ('ip', 'ffr')
"""

from __future__ import annotations

import fedfred as economic

# edgar-sec and toros are installed with this package and are not re-exported
# yet. Planned: ``import edgar_sec as financial``.

__all__ = ["economic"]
