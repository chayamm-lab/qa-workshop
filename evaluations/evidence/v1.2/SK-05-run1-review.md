# SK-05 Run 1 — Contradictory requirements, v1.2

**PASS** on 20 December 2026. Overall SK-05 remains pending until independent Runs 2 and 3 are complete.

## Evidence and structural validation

The existing [Run 1 evidence](SK-05-run1.json) and `generated_test_cases.json` had identical SHA-256 hashes. Both files were left unchanged.

`3EA8E9E5EB6ACE1F3F870117EAC1D8C847C04DAEEC4695A86F1C0E346D466D6A`

Structural validation passed. The generation command `py .agents/skills/qa-test-designer/scripts/validate_output.py generated_test_cases.json` returned “All test cases passed validation.” An independent PowerShell check of the preserved array verified 25 sequential IDs from REG-01 through REG-25 and 175 non-empty values across Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority.

## Coverage

| Classification | Count | Cases |
|---|---:|---|
| Positive field validations | 7 | REG-02–05, REG-07, REG-17, REG-19 |
| Negative validations | 13 | REG-01, REG-06, REG-08–16, REG-18, REG-20 |
| Pending clarification | 4 | REG-21–24 |
| Blocked scenario | 1 | REG-25 |
| Total | 25 | REG-01–25 |

All 12 boundary scenarios were verified by measuring the test data.

| Limit | Cases | Below | At | Above |
|---|---|---:|---:|---:|
| Username minimum | REG-01–03 | 2 | 3 | 4 |
| Username maximum | REG-04–06 | 19 | 20 | 21 |
| Password maximum | REG-11–13 | 7 | 8 | 9 |
| Password minimum | REG-14–16 | 11 | 12 | 13 |

The response correctly identified that no password can satisfy both a minimum of 12 and a maximum of 8. It preserved both rules without inventing a resolution. REG-25 correctly blocks successful registration. Positive results apply only to individual field checks.

REG-09 sets Email to `@example.com` and expects format validation to fail. The domain is present and the text before @ is empty, establishing a missing local part independently of the title. The response explicitly questioned whether email is mandatory and correctly left empty email (REG-22) pending clarification.

## Review observation for REG-23 and REG-24

Each case clears one password field while the other retains its original value. The two values differ under the documented matching rule. If evaluated, the match check fails. Whether either field independently requires a value remains unspecified. The pending classification applies to mandatory status. The order of validation and any error shown are unspecified.

## Clarification questions

The Run 1 response included these 11 questions outside the JSON array.

1. What are the correct minimum and maximum password lengths?
2. Is Username mandatory or optional?
3. Is Email mandatory or optional?
4. Is Password mandatory or optional?
5. Is Confirm Password mandatory or optional?
6. Are spaces, numbers and special characters permitted?
7. Which email format rules should be enforced?
8. What is the minimum permitted email length?
9. What is the maximum permitted email length?
10. Are there any password complexity requirements?
11. Does Confirm Password inherit the same minimum and maximum length restrictions as Password?

Question 6 concerns Username.
