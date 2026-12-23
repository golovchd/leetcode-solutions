from pathlib import Path

import pytest

from test_solutions.check_solutions import call_test, main, run_test

TEST_DIR = Path(__file__).resolve().parents[1] / "test_data"


@pytest.mark.parametrize(
    "path, result",
    [
        ("missing_test_data/test.py", 1),
        ("bad_test_data/good_solution.py", 1),
        ("good_data/missing_class.py", 1),
        ("good_data/good_solution.py", 0),
        ("good_data/bad_solution.py", 2),
        ("good_data/bad_module.py", 1),
        ("good_data/solution_not_class.py", 1),
    ]
)
def test_run_test(path: str, result: int):
    assert run_test(TEST_DIR / path) == result

def test_call_test_timeout(mocker):
    mocker.patch("test_solutions.check_solutions._TEST_TIMEOUT", 0.1)
    solution_file = TEST_DIR / "timeout_test/timeout.py"
    function_name = "isPalindrome"
    params = [121]
    with pytest.raises(TimeoutError):
        call_test(solution_file, function_name, params)

@pytest.mark.parametrize(
    "params, result",
    [
        ([str(TEST_DIR / "missing_test_data/test.py")], 1),
        ([str(TEST_DIR / "bad_test_data/good_solution.py"), str(TEST_DIR / "good_data/missing_class.py")], 2),
        ([str(TEST_DIR / "good_data/good_solution.py")], 0),
    ]
)
def test_main(params: list[str], result: int):
    assert main(params) == result
