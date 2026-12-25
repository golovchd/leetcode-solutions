import argparse
import importlib.util
import json
import logging
import sys
from collections.abc import Iterable
from pathlib import Path
from typing import Any

_DATA_FUNC = "function_name"
_DATA_CASES = "test_cases"

TEST_DATA = "test_cases.json"
PARAMS_REF = "params"
RESULT_REF = "result"

LOG_LEVELS = [
    logging.CRITICAL,
    logging.ERROR,
    logging.WARNING,  # Default (score = 0)
    logging.INFO,     # -v          (score = 1)
    logging.DEBUG,    # -vv         (score = 2)
]

def load_class_from_path(file_path: Path, class_name: str) -> type:
    resolved = file_path.resolve()
    module_name = f"_dynamic_{resolved.stem}_{abs(hash(resolved))}"

    spec = importlib.util.spec_from_file_location(module_name, resolved)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module spec from {resolved}")

    module = importlib.util.module_from_spec(spec)
    # Register before exec_module so dataclasses, pickle, and annotations work
    sys.modules[module_name] = module
    try:
        spec.loader.exec_module(module)
    except Exception:
        sys.modules.pop(module_name, None)
        raise

    obj = getattr(module, class_name)
    if not isinstance(obj, type):
        raise TypeError(f"{class_name!r} in {resolved} is not a class")
    return obj


def get_test_cases(test_data_file: Path, test_cls: type | None = None) -> tuple[str, list[dict[str, Any]]]:
    with open(test_data_file, encoding="utf-8") as file:
        data = json.load(file)

    for key in [_DATA_FUNC, _DATA_CASES]:
        if not key in data:
            raise ValueError(f"Missing {key} in {test_data_file}")

    for test_case in data[_DATA_CASES]:
        if any(not key in test_case for key in [PARAMS_REF, RESULT_REF]):
            raise ValueError(f"Bad test case {test_case} in {test_data_file}")
        if not isinstance(test_case[PARAMS_REF], list):
            raise TypeError(f"{PARAMS_REF} must be list")

    if test_cls is None:
        return data[_DATA_FUNC], data[_DATA_CASES]

    getattr(test_cls(), data[_DATA_FUNC])
    return data[_DATA_FUNC], data[_DATA_CASES]


def configure_logging(verbose: int, quiet: int) -> None:
    default_index = LOG_LEVELS.index(logging.WARNING)
    index = max(0, min(len(LOG_LEVELS) - 1, default_index + verbose - quiet))
    level = LOG_LEVELS[index]

    logging.basicConfig(
        level=level,
        format="%(asctime)s %(levelname)s: %(name)s: %(message)s",
    )


def parse_arguments(description: str, argv: Iterable[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("files", nargs="+", type=Path, help="One or more input files")
    parser.add_argument(
        "-v",
        "--verbose",
        action="count",
        default=0,
        help="Increase verbosity (-v for INFO, -vv for DEBUG)",
    )
    parser.add_argument(
        "-q",
        "--quiet",
        action="count",
        default=0,
        help="Decrease verbosity (-q for ERROR, -qq for CRITICAL)",
    )

    args = parser.parse_args(args=argv)
    configure_logging(args.verbose, args.quiet)
    return args
