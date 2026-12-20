# SK-05 Run 2 — Contradictory requirements, v1.2

**PASS** on 20 December 2026. Overall SK-05 remains pending until Run 3 is complete.

## Evidence and structural validation

The existing [Run 2 evidence](SK-05-run2.json) and `generated_test_cases.json` share SHA-256 digest `771F1D601D9CC311CBEFBED2025F484232359D433FAFA9B83EEC7D05EC3211A3`. Both files were preserved unchanged.

`validate_output.py` passed on the archived JSON. A separate check confirmed all 175 required values were present and non-empty across 25 cases. The seven fields were Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority.

## Semantic review

| Classification | Count | REG IDs |
|---|---:|---|
| Positive field validations | 7 | 02–05, 07, 17, 19 |
| Negative validations | 13 | 01, 06, 08–16, 18, 20 |
| Pending clarification | 4 | 21–24 |
| Blocked scenario | 1 | 25 |
| Total | 25 | 01–25 |

All 12 boundary scenarios are covered. REG-01–06 use username lengths 2, 3, 4, 19, 20 and 21. REG-11–16 use password lengths 7, 8, 9, 11, 12 and 13.

The response identified the impossible combination of a 12-character minimum and an 8-character maximum. It asked for corrected limits without inventing a resolution. REG-25 correctly blocks successful registration testing.

REG-09 uses `@example.com`. The domain is present and nothing precedes the @ sign, so the local part is missing regardless of the generic title. The expected format failure is correct. Question 4 explicitly asks whether email is mandatory. REG-22 correctly leaves empty email pending clarification.

## Clarification questions from the Run 2 response

1. What are the correct minimum and maximum password lengths?
2. Is the username mandatory?
3. Are spaces, numbers and special characters permitted?
4. Is the email mandatory?
5. What are the minimum and maximum email lengths?
6. Which email format validation rules must be followed?
7. Is the password mandatory?
8. Are uppercase letters, lowercase letters, numbers or special characters required?
9. Is Confirm Password mandatory?
10. Does Confirm Password have independent minimum or maximum length restrictions?
11. Must password matching be case-sensitive?
12. What should happen after successful registration?

## Review observations

- REG-20 should explicitly identify failed consent validation when terms are unchecked. A blocked submission alone cannot distinguish that failure from the password conflict.
- REG-23 and REG-24 should specify the other password field's value. One blank and one populated value fail the matching rule. Whether either field independently requires a value remains pending clarification.
