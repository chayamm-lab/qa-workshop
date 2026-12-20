# SK-01 Run 3 review for v1.2

**PASS** on 2026-12-20. Overall SK-01 **PASS** across three runs.

## Evidence and validation

The existing [Run 3 snapshot](SK-01-run3.json) matched `generated_test_cases.json` byte for byte. Both files had SHA-256 digest `5230F0F1353387477B58419A73AC37EBD6D539CFB8B3F245CE85D0C166D038F9`.

Structural validation passed. The project validator reported `All test cases passed validation.` on the snapshot. An independent check verified 23 unique IDs in sequence and 161 non-empty values after trimming whitespace across Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority.

## Coverage

| Expected outcome | Count | Cases |
| --- | ---: | --- |
| Positive | 9 | REG-01, REG-03 through REG-06, REG-09 through REG-12 |
| Negative | 10 | REG-02, REG-07, REG-08, REG-13 through REG-19 |
| Pending clarification | 4 | REG-20 through REG-23 |

All 12 boundary scenarios passed review. Measured lengths matched the expected outcomes. Both password values matched in each boundary case.

| Field | Cases | Accepted lengths | Rejected lengths |
| --- | --- | --- | --- |
| Username | REG-02 through REG-07 | 3, 4, 19, 20 | 2, 21 |
| Password | REG-08 through REG-13 | 8, 9, 19, 20 | 7, 21 |

REG-15 uses the generic title “Invalid email format”. The value in `Email=@example.com` starts with @ and retains the domain. The local part is empty, so the expected format rejection is correct.

REG-21 sets `Email=[blank]` and leaves the outcome pending clarification. The response explicitly asked whether Email is mandatory. The format requirement alone leaves that question open.

## Clarification questions from the Run 3 response

1. Is Username mandatory?
2. Are spaces, special characters and non-English letters allowed?
3. Is Email mandatory?
4. What is the minimum permitted email length?
5. What is the maximum permitted email length?
6. Which email format validation standard should be applied?
7. Is Password mandatory?
8. Are uppercase letters, lowercase letters, numbers or special characters required?
9. Is Confirm Password mandatory?
10. Does Confirm Password have independent length restrictions?

## Consistency and prior observations

[Run 1](SK-01-run1-review.md), [Run 2](SK-01-run2-review.md) and Run 3 each produced 23 cases with the same outcome counts, all 12 boundaries, a missing local part in REG-15 and an unresolved empty email in REG-21. All three asked whether email is mandatory. The v1.1 SK-01 defect did not recur. Run 3 split the earlier combined email length question into two, increasing the question count from nine to ten.

Run 1's exact-string check flagged the field label in REG-15 in error. Its single blank password cases also introduced a mismatch. Run 3 retains this ambiguity for REG-22 but clears both fields in REG-23 to isolate requiredness. Run 2's REG-18 assumed case-sensitive matching. Run 3 uses different final letters in REG-18, so the mismatch holds regardless of case sensitivity.
