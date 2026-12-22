import logging
import sys
from collections.abc import Iterable

from test_solutions.utils import TEST_DATA, get_test_cases, parse_arguments

logger = logging.getLogger(__name__)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_arguments("Check test case files.", argv or sys.argv)

    result = 0
    for test_file in args.files:
        if test_file.exists() and test_file.name == TEST_DATA:
            try:
                logger.info(f"Checking test cases in {test_file}")
                get_test_cases(test_file)
            except (ValueError, AttributeError):
                logger.exception(f"Bad test data {test_file}")
                return 1

    return result


if __name__ == "__main__":
    exit(main())
