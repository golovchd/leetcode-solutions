from pathlib import Path

import pytest

from test_solutions.check_test_cases import main

TEST_DIR = Path(__file__).resolve().parents[1] / "test_data"


@pytest.mark.parametrize(
    "params, result",
    [
        ([str(TEST_DIR / "bad_test_data/test_cases.json"), str(TEST_DIR / "good_data/test_cases.json")], 1),
        ([str(TEST_DIR / "good_data/test_cases.json")], 0),
    ]
)
def test_main(params: list[str], result: int):
    assert main(params) == result
