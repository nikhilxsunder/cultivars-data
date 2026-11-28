# filepath: /src/cultivars_data/__about__.py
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
r"""Package metadata: the single source of the version and the identity strings.

The build reads ``__version__`` from this file (``[tool.hatch.version]``
in ``pyproject.toml`` points here), so the distribution's version and
the installed package's agree by construction rather than by a release
checklist; bump it here and nowhere else. The remaining names are the
identity strings the distribution metadata shares -- title, one-line
and long descriptions, author, licence, repository and documentation
URLs -- kept as plain module attributes.

The version follows PEP 440. The package is in its ``0.0.x`` series:
any release may rename or remove a name, and ``CHANGELOG.md`` says
which. A final ``1.0.0`` is the point after which the names this
package defines are stable and removals go through a deprecation cycle.

Example:
    >>> import re
    >>> from cultivars_data.__about__ import __version__, __title__, __license__
    >>> __title__, __license__
    ('cultivars-data', 'MIT')
    >>> bool(re.fullmatch(r"\d+\.\d+\.\d+((a|b|rc)\d+)?(\.post\d+)?(\.dev\d+)?", __version__))
    True
"""

__title__ = "cultivars-data"
__description__ = (
    "The data layer for cultivars: clients for public economic and financial data,"
    " re-exported under one import."
)
__summary__ = "The data layer for cultivars."
__version__ = "0.0.1"
__copyright__ = "Copyright (c) 2026 Nikhil Sunder"
__author__ = "Nikhil Sunder"
__email__ = "nsunder724@gmail.com"
__license__ = "MIT"
__repository__ = "https://github.com/nikhilxsunder/cultivars-data"
__docs__ = "https://github.com/nikhilxsunder/cultivars-data#readme"
