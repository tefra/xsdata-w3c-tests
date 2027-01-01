import fcntl
import functools
import importlib
import logging
import os
import sys
import tempfile
from pathlib import Path
from typing import Any

import pytest
import xmlschema
from click.testing import CliRunner
from lxml import etree
from xsdata.cli import cli
from xsdata.formats.dataclass.context import XmlContext
from xsdata.formats.dataclass.filters import Filters
from xsdata.formats.dataclass.parsers import XmlParser
from xsdata.formats.dataclass.parsers.config import ParserConfig
from xsdata.formats.dataclass.serializers import PycodeSerializer, XmlSerializer
from xsdata.formats.dataclass.serializers.config import SerializerConfig
from xsdata.models.config import GeneratorConfig
from xsdata.utils import text
from xsdata.utils.testing import load_class

log = logging.getLogger()

root = Path(__file__).absolute().parent.parent
w3c = root.joinpath("w3c")
output = root.joinpath("output")
os.chdir(w3c.parent)
config = SerializerConfig(indent="  ")
parser_config = ParserConfig(fail_on_unknown_attributes=True)
filters = Filters(GeneratorConfig())


def assert_bindings(
    schema: str,
    instance: str,
    class_name: str,
    version: str,
    mode: str,
    save_output: bool,
    output_format: str,
    structure_style: str,
    extra_schemas: tuple[str, ...] = (),
):
    __tracebackhide__ = True

    schema_path = Path(schema)
    pck_arr = list(map(text.snake_case, schema_path.parts))
    package = f"output.models.{'.'.join(pck_arr)}"
    schema_paths = tuple(w3c.joinpath(path) for path in (schema, *extra_schemas))

    if mode == "build":
        # The same class name in two schemas makes the root class ambiguous
        combine = structure_style == "single-package"
        sources = schema_paths if combine else schema_paths[:1]
        result = generate_models(
            sources, package, class_name, output_format, structure_style
        )
        if isinstance(result, Exception):
            raise result
        return

    clazz = import_class(package, class_name)

    models_package = filters.package_name(package)
    if clazz is not None:
        levels = package.count(".")
        models_package = ".".join(clazz.__module__.split(".")[: levels + 1])

    ns_map: dict[str | None, str] = {}
    instance_path = w3c.joinpath(instance)
    context = XmlContext(class_type=output_format, models_package=models_package)
    parser = XmlParser(context=context, config=parser_config)
    try:
        obj = parser.from_path(instance_path, clazz, ns_map)
    except Exception:
        skip_invalid(get_validator(schema_paths, version), instance_path)
        raise

    save_path = None
    if save_output:
        caller = sys._getframe(1).f_code.co_name
        save_path = output.joinpath(caller).joinpath(instance_path.name)
        save_path.parent.mkdir(parents=True, exist_ok=True)

    assert_xml_bindings(
        context,
        obj,
        ns_map,
        schema_paths,
        instance_path,
        save_path,
        version,
    )


def assert_xml_bindings(
    context: XmlContext,
    obj: Any,
    ns_map: dict[str | None, str],
    schema_paths: tuple[Path, ...],
    instance_path: Path,
    save_path: Path | None,
    version: str,
):
    __tracebackhide__ = True

    schema_validator = get_validator(schema_paths, version)
    if schema_validator is None:
        skip_invalid(schema_validator, instance_path)

    try:
        xsdata_xml = XmlSerializer(context=context, config=config).render(obj, ns_map)
        if save_path:
            save_path.write_text(xsdata_xml)
            code = PycodeSerializer(context=context).render(obj)
            save_path.with_suffix(".py").write_text(code)

        return assert_valid(schema_validator, etree.fromstring(xsdata_xml.encode()))
    except Exception:
        skip_invalid(schema_validator, instance_path)
        raise


def skip_invalid(validator: Any, instance_path: Path):
    """Skip the test if the original schema or instance is invalid."""
    __tracebackhide__ = True
    if validator is None:
        pytest.skip("Schema validator failed on parsing definition")

    try:
        assert_valid(validator, etree.parse(str(instance_path)))
    except Exception:  # noqa: BLE001
        pytest.skip("Original instance failed to validate!")


def assert_valid(validator, tree):
    __tracebackhide__ = True
    validator.validate(tree)


def import_class(package: str, class_name: str) -> Any:
    """Import a class from the committed models generated in build mode.

    The package name goes through the generator's naming conventions, e.g.
    reserved words get a `_pkg` suffix. The package __init__ re-exports
    every generated class, regardless of the structure style.
    Returns None when the schema produced no models.
    """
    try:
        module = importlib.import_module(filters.package_name(package))
        return getattr(module, class_name)
    except (ModuleNotFoundError, AttributeError):
        return None


@functools.lru_cache(maxsize=5)
def generate_models(
    schema_paths: tuple[Path, ...],
    package: str,
    class_name: str,
    output_format: str,
    structure_style: str,
):
    """Generate the models for the schemas and load the root class.

    Tests sharing a schema can run on different xdist workers at the same
    time. A lock per package serializes them, otherwise one worker can
    rewrite the files while the other one is still running ruff on them.
    """
    lock = Path(tempfile.gettempdir()).joinpath(f"xsdata-w3c-{package}.lock")
    with lock.open("w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)

        runner = CliRunner()
        result = runner.invoke(
            cli,
            [
                "generate",
                *map(str, schema_paths),
                "-ss",
                structure_style,
                "-p",
                package,
                "-o",
                output_format,
                "--compound-fields",
                "--wrapper-fields",
            ],
        )

        if result.exception:
            return result.exception

        try:
            return load_class(result.output, class_name)
        except ModuleNotFoundError:
            return None


@functools.lru_cache(maxsize=5)
def get_validator(paths: tuple[Path, ...], version: str):
    return initialize_validator(paths, version)


def initialize_validator(paths: tuple[Path, ...], version: str):
    try:
        __tracebackhide__ = True
        sources = [str(path) for path in paths]
        if version == "1.1":
            return xmlschema.XMLSchema11(sources)
        else:
            return xmlschema.XMLSchema10(sources)
    except Exception:  # noqa: BLE001
        return None
