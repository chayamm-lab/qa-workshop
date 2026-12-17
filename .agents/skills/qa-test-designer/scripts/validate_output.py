import json
import sys
from typing import Any, cast

required_fields = [
    "Test Case ID",
    "Title",
    "Preconditions",
    "Test Steps",
    "Test Data",
    "Expected Result",
    "Priority"
]


def validate_test_case(test_case: dict[str, str]) -> list[str]:
    missing = [
        field for field in required_fields
        if not str(test_case.get(field, "") or "").strip()
    ]
    return missing


def validate_all(test_cases: list[dict[str, str]]) -> bool:
    is_valid = True

    for index, test_case in enumerate(test_cases, start=1):
        missing = validate_test_case(test_case)

        if missing:
            print(f"Test case {index}: Missing fields: {missing}")
            is_valid = False

    return is_valid


if __name__ == "__main__":
    file_path = sys.argv[1]

    with open(file_path, encoding="utf-8") as file:
        test_cases = json.load(file)

    if not isinstance(test_cases, list) or not test_cases:
        print("Expected a non-empty list of test cases.")
        sys.exit(1)
        
    test_cases = cast(list[Any], test_cases)

    if not all(isinstance(case, dict) for case in test_cases):
        print("Each test case must be a dictionary.")
        sys.exit(1)

    if validate_all(test_cases):
        print("All test cases passed validation.")
    else:
        sys.exit(1)