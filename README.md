# xsData W3C tests

[![Build Status](https://github.com/tefra/xsdata-w3c-tests/workflows/tests/badge.svg)](https://github.com/tefra/xsdata-w3c-tests/actions)

Runs the [xsdata](https://github.com/tefra/xsdata) code generator and XML bindings
against the [W3C XML Schema 1.1 test suite](https://github.com/w3c/xsdtests). xsdata
runs these tests on every commit.

xsdata isn't a validator, so the suite only includes the tests with a valid schema and a
valid instance. About 12k instance tests are left out.

## Setup

The W3C tests are a git submodule.

```console
$ git clone --recurse-submodules https://github.com/tefra/xsdata-w3c-tests
$ cd xsdata-w3c-tests
$ mise run install
```

Without [mise](https://mise.jdx.dev), create a virtual environment and run
`pip install -r requirements.txt`.

## Build mode

Generates the models for every schema and saves them under `output/models`.

```console
$ pytest -n auto --mode build
```

The models are committed. Rebuild them after a change in xsdata and commit the diff, CI
fails if they are out of date.

## XSD mode

Parses every instance with the committed models, serializes it back to XML and validates
the result with [xmlschema](https://github.com/sissaschool/xmlschema).

```console
$ pytest -n auto --mode xsd
```

About 14,650 tests pass. 37 are skipped and a few are expected to fail.

It doesn't compare the values with the original document, only that the output is valid.

Add `--save-output` to save the documents as XML and python code under `output`.

### Skipped tests

A test is skipped when the output can't be checked, because the validator rejects the
original schema or instance. Most of them:

- use XML 1.1 characters or old Unicode and date formats
- refer to types or schemas that are missing or not listed in the test
- use XPath conditions the validator can't evaluate

## Output formats

Both modes generate dataclasses by default. Use `--output-format` for the
[attrs](https://github.com/tefra/xsdata-attrs) and
[pydantic](https://github.com/tefra/xsdata-pydantic) plugins. Build the models first and
don't commit them.

```console
$ pytest -n auto --mode build --output-format pydantic
$ pytest -n auto --mode xsd --output-format pydantic
```

## Update the W3C tests

`generate.py` writes the test cases from the W3C metadata. It marks the tests that
failed in the last run as `xfail`, so run them first.

```console
$ git submodule update --remote w3c
$ mise run test
$ mise run generate
$ mise run build
```
