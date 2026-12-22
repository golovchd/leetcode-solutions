import logging
from collections.abc import Iterable
from pathlib import Path

import pytest

from test_solutions.utils import (_DATA_CASES, _DATA_FUNC, PARAMS_REF, configure_logging,
                                  get_test_cases, load_class_from_path, parse_arguments)

TEST_DIR = Path(__file__).resolve().parents[1] / "test_data"


class TestSolution:
    def isPalindrome(self, value: int) -> bool:
        return True


@pytest.mark.parametrize(
    "json_file, expected_exception, message",
    [
        ("good_case.json", None, None),
        ("bad_case_1.json", ValueError, None),
        ("bad_case_2.json", ValueError, "Missing {_DATA_FUNC} in {test_data_file}"),
        ("bad_case_3.json", ValueError, "Missing {_DATA_CASES} in {test_data_file}"),
        ("bad_case_4.json", ValueError, "Missing {_DATA_FUNC} in {test_data_file}"),
        ("bad_case_5.json", ValueError, r"Bad test case {{'paramsX': \[121\], 'result': True}} in {test_data_file}"),
        ("bad_case_6.json", ValueError, r"Bad test case {{'params': \[121\], 'resultX': True}} in {test_data_file}"),
        ("bad_case_7.json", AttributeError, "'TestSolution' object has no attribute 'isPalindromeX'"),
        ("bad_case_8.json", TypeError, "{PARAMS_REF} must be list"),
    ],
)
def test_get_test_cases(caplog, json_file: str, expected_exception: type[Exception] | None, message: str | None):
    caplog.set_level(logging.DEBUG)
    test_data_file = TEST_DIR / json_file
    if expected_exception is None:
        get_test_cases(test_data_file)
        get_test_cases(test_data_file, TestSolution)
    elif message is None:
        with pytest.raises(expected_exception):
            get_test_cases(test_data_file, TestSolution)
    else:
        with pytest.raises(expected_exception, match=message.format(
                PARAMS_REF=PARAMS_REF, _DATA_FUNC=_DATA_FUNC, _DATA_CASES=_DATA_CASES, test_data_file=test_data_file)):
            get_test_cases(test_data_file, TestSolution)


@pytest.mark.parametrize(
    "verbose, quiet, result",
    [
        (0, 0, 30),
        (1, 0, 20),
        (2, 0, 10),
        (0, 1, 40),
    ]
)
def test_configure_logging(verbose: int, quiet: int, result: int, monkeypatch):
    test_level = []

    def fake_basicConfig(level: int, format: str) -> None:
        test_level.append(level)

    monkeypatch.setattr(logging, "basicConfig", fake_basicConfig)
    configure_logging(verbose, quiet)
    assert test_level[-1] == result


def test_load_class_from_path():
    with pytest.raises(ImportError):
        load_class_from_path(TEST_DIR / "non-existen.abc", "dummy")


@pytest.mark.parametrize(
    "argv, verbose, quiet, files",
    [
        (["test.py"], 0, 0, [Path("test.py")]),
        (["test.py", "-vv"], 2, 0, [Path("test.py")]),
        (["test.py", "-qqq"], 0, 3, [Path("test.py")]),
        (["test1.py", "test2.py"], 0, 0, [Path("test1.py"), Path("test2.py")]),
        (["-v", "test1.py", "test2.py"], 1, 0, [Path("test1.py"), Path("test2.py")]),
        (["-v", "test1.py", "test2.py", "-qq"], 1, 2, [Path("test1.py"), Path("test2.py")]),
    ]
)
def test_parse_arguments(argv: Iterable[str], verbose: int, quiet: int, files: list[Path]):
    args = parse_arguments("abc", argv)
    assert args.verbose == verbose
    assert args.quiet == quiet
    assert args.files == files
