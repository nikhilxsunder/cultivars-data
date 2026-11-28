# filepath: /tests/test_package.py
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
"""Tests of the package surface: the re-export, the metadata and the import.

Everything here runs offline and with no API key. Nothing calls a
provider, and the one test about network behavior checks that importing
the package does not try to.
"""

from __future__ import annotations

import importlib.metadata
import os
import re
import subprocess
import sys

import fedfred

import cultivars_data
from cultivars_data import __about__

_IMPORT_WITH_NETWORK_REFUSED = """
import socket


def _refuse(*args, **kwargs):
    raise AssertionError("importing cultivars_data opened a connection")


socket.socket.connect = _refuse
socket.create_connection = _refuse

import cultivars_data

print(cultivars_data.economic.__name__)
"""


def test_economic_is_the_fedfred_module() -> None:
    """The re-export is the client module itself, not a wrapper around it."""
    assert cultivars_data.economic is fedfred


def test_all_lists_the_reexports() -> None:
    """``__all__`` names exactly the clients that have a name here."""
    assert cultivars_data.__all__ == ["economic"]


def test_import_makes_no_request_and_needs_no_key() -> None:
    """A fresh interpreter imports the package with sockets refused and no key set."""
    env = {name: value for name, value in os.environ.items() if name != "FRED_API_KEY"}
    done = subprocess.run(
        [sys.executable, "-c", _IMPORT_WITH_NETWORK_REFUSED],
        capture_output=True,
        check=False,
        env=env,
        text=True,
    )
    assert done.returncode == 0, done.stderr
    assert done.stdout.strip() == "fedfred"


def test_version_is_pep440_and_matches_the_distribution() -> None:
    """``__version__`` is a PEP 440 version and is the installed distribution's."""
    pattern = r"\d+\.\d+\.\d+((a|b|rc)\d+)?(\.post\d+)?(\.dev\d+)?"
    assert re.fullmatch(pattern, __about__.__version__)
    assert importlib.metadata.version("cultivars-data") == __about__.__version__


def test_identity_strings_name_this_package() -> None:
    """The identity strings are this package's, not those of the repository it was split from."""
    assert __about__.__title__ == "cultivars-data"
    assert __about__.__repository__ == "https://github.com/nikhilxsunder/cultivars-data"
    assert __about__.__license__ == "MIT"
