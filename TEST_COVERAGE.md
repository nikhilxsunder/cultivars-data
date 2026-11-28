# Test Coverage Report

Last updated: 2026-11-28

## Coverage Summary

Overall coverage: 100%

## Detailed Coverage

```
/home/runner/work/cultivars-data/cultivars-data/.venv/lib/python3.14/site-packages/pytest_asyncio/plugin.py:306: PytestDeprecationWarning: The configuration option "asyncio_default_fixture_loop_scope" is unset.
The event loop scope for asynchronous fixtures will default to the fixture scope. Future versions of pytest-asyncio will default the loop scope for asynchronous fixtures to "function" scope. Set the default fixture loop scope explicitly in order to avoid unexpected behavior in the future. Valid fixture loop scopes are: "function", "class", "module", "package", "session". Set it to "fixture-scope" to keep the current behavior.

  warnings.warn(PytestDeprecationWarning(_DEFAULT_FIXTURE_LOOP_SCOPE_UNSET))
============================= test session starts ==============================
platform linux -- Python 3.14.4, pytest-9.2.0, pluggy-1.7.0
rootdir: /home/runner/work/cultivars-data/cultivars-data
configfile: pyproject.toml
plugins: anyio-4.16.0, hypothesis-6.170.23, asyncio-1.5.0, mock-3.17.0, cov-7.1.0, platformdirs-4.14.9
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 7 items

tests/test_package.py .....                                              [ 71%]
src/cultivars_data/__init__.py .                                         [ 85%]
src/cultivars_data/__about__.py .                                        [100%]

================================ tests coverage ================================
_______________ coverage: platform linux, python 3.14.4-final-0 ________________

Name                              Stmts   Miss  Cover   Missing
---------------------------------------------------------------
src/cultivars_data/__about__.py      10      0   100%
src/cultivars_data/__init__.py        3      0   100%
---------------------------------------------------------------
TOTAL                                13      0   100%
Coverage HTML written to dir htmlcov
Coverage XML written to file coverage.xml
============================== 7 passed in 2.28s ===============================
```

## Running Test Coverage Locally

To run the test suite with coverage:

```bash
pytest --cov=src/cultivars_data tests/
```

For a detailed HTML report:

```bash
pytest --cov=src/cultivars_data tests/ --cov-report=html
```

Then open `htmlcov/index.html` in your browser to view the report.

## Coverage Goals

- Maintain at least 80% overall coverage
- All public APIs should have 100% coverage
- Focus on testing edge cases and error conditions
