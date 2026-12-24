import logging
import multiprocessing
import sys
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from test_solutions.utils import (PARAMS_REF, RESULT_REF, TEST_DATA, get_test_cases,
                                  load_class_from_path, parse_arguments)

_CLASS_NAME = "Solution"
_TEST_TIMEOUT = 3.0

logger = logging.getLogger(__name__)


def _worker(solution_file: Path, test_function_name: str, params: list[Any], queue: multiprocessing.Queue[tuple[bool, Any]],) -> None:
    try:
        solution_cls = load_class_from_path(solution_file, _CLASS_NAME)
        test_func = getattr(solution_cls(), test_function_name)
        queue.put((True, test_func(*params)))
    except BaseException as exc:
        queue.put((False, exc))


def call_test(solution_file: Path, test_function_name: str, params: list[Any]) -> Any:
    ctx = multiprocessing.get_context("spawn")
    queue: multiprocessing.Queue[tuple[bool, Any]] = ctx.Queue()
    process = ctx.Process(
        target=_worker,
        args=(solution_file, test_function_name, params, queue)
    )
    process.start()
    process.join(_TEST_TIMEOUT)

    if process.is_alive():
        process.terminate()
        process.join(timeout=1.0)
        if process.is_alive():
            process.kill()
            process.join()
        raise TimeoutError()

    if queue.empty():
        raise RuntimeError()

    ok, payload = queue.get()
    if not ok:
        raise payload
    return payload


# Expecting test_case.json with dict:
# "function_name" and "test_cases" that is an array of the dict {"params": x, "result": true|false}
def run_test(solution_file: Path) -> int:
    logger.info(f"Running tests for {solution_file}")
    test_data_file = solution_file.parent / TEST_DATA
    if not test_data_file.exists():
        logger.error(f"Missing {test_data_file} for {solution_file}, skipped tests")
        return 1

    try:
        solution_cls = load_class_from_path(solution_file, _CLASS_NAME)
    except (TypeError, AttributeError, SyntaxError):
        logger.error(f"Missing required class {_CLASS_NAME} in {solution_file}")
        return 1

    try:
        test_function_name, test_cases = get_test_cases(test_data_file, solution_cls)
    except (ValueError, AttributeError):
        logger.exception(f"Bad test data {test_data_file} for {solution_file}")
        return 1

    result = 0
    for test_case in test_cases:
        logger.debug(f"Starting test case {test_case}")
        try:
            test_result = call_test(solution_file, test_function_name, test_case[PARAMS_REF])
        except TimeoutError:
            logger.error(f"Timed out {test_function_name} in {solution_file} on {test_case[PARAMS_REF]}")
            result += 1
            continue
        except RuntimeError:
            logger.error(f"Failed to execute {test_function_name} in {solution_file} on {test_case[PARAMS_REF]}")
            result += 1
            continue
        except BaseException:
            logger.exception(f"Failed to execute {test_function_name} in {solution_file} on {test_case[PARAMS_REF]}")
            result += 1
            continue
        if test_result != test_case[RESULT_REF]:
            logger.error(f"{solution_file} failed on {test_case[PARAMS_REF]}, got {test_result}, expected {test_case[RESULT_REF]}")
            result += 1

    logger.info(f"Completed tests for {solution_file}")
    return result


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_arguments("Runs Solutinos against test cases.", argv or sys.argv)

    result = 0
    for test_file in args.files:
        if test_file.exists() and test_file.suffix == ".py":
            result += run_test(test_file)

    return result


if __name__ == "__main__":
    exit(main())
