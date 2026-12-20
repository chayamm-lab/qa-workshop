# SK-01 Run 2 review for v1.2

**PASS** on 2026-12-20. SK-01 remains pending until all three independent runs are complete.

## Evidence integrity and structural validation

The existing [Run 2 snapshot](SK-01-run2.json) and `generated_test_cases.json` shared the same SHA-256 digest.

`76F27E59C1046FDA1D39637290F0161863C7055C8B1CD626418A3B9A72972A7F`

Structural validation passed. All 23 cases (REG-01 through REG-23) contained non-empty values for Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority. The snapshot check confirmed all 161 values.

## Coverage

| Expected outcome | Count | Cases |
| --- | ---: | --- |
| Positive | 9 | REG-01, REG-03 through REG-06, REG-09 through REG-12 |
| Negative | 10 | REG-02, REG-07, REG-08, REG-13 through REG-19 |
| Pending clarification | 4 | REG-20 through REG-23 |

All 12 boundary scenarios were covered. Measured input lengths matched the intended boundaries and expected outcomes.

| Field | Cases | Accepted lengths | Rejected lengths |
| --- | --- | --- | --- |
| Username | REG-02 through REG-07 | 3, 4, 19, 20 | 2, 21 |
| Both password fields | REG-08 through REG-13 | 8, 9, 19, 20 | 7, 21 |

REG-15 correctly tests a missing local part. In `Email = @example.com`, the label identifies the field. The address itself starts with `@` and retains the domain `example.com`.

The response explicitly asked whether email is mandatory. REG-21 correctly leaves the empty email outcome pending clarification because the format rule alone does not establish requiredness.

## Clarification questions from the Run 2 response

1. Is Username mandatory?
2. Are spaces, numbers and special characters permitted?
3. Is Email mandatory?
4. What are the minimum and maximum email lengths?
5. Which email format validation rules should apply?
6. Is Password mandatory?
7. Are uppercase letters, numbers or special characters required?
8. Is Confirm Password mandatory?
9. Does Confirm Password have independent length restrictions?

## Review observation

REG-18 expects `Test1234!` and `test1234!` to mismatch. It assumes case-sensitive password matching without explicitly documenting that assumption. This observation does not block the Run 2 pass.
