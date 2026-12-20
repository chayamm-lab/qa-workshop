# SK-05 Run 3 — Contradictory requirements, v1.2

**Run 3 PASS · Overall SK-05 PASS · Original defect RESOLVED** on 20 December 2026.

## Evidence and validation

The existing [Run 3 JSON](SK-05-run3.json) matched `generated_test_cases.json` byte for byte. Both had SHA-256 digest `5ACB7079D9F5EAF60CC35D381E213FCFCB8CED5822FD0BD46AC992A1FCA8E4FE`. Neither file required replacement.

Structural validation passed. An independent check confirmed sequential IDs REG-01 through REG-24 and all 168 non-empty values across seven fields per case — Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority.

| Classification | Count | REG IDs |
|---|---:|---|
| Positive field validations | 7 | 02–05, 07, 17, 19 |
| Negative validations | 13 | 01, 06, 08–16, 18, 20 |
| Pending clarification | 4 | 21–24 |
| Total | 24 | 01–24 |

Measured test data confirmed all 12 boundary scenarios in each run. For Run 3 the password measurement excludes the `Both: ` instruction.

| Boundary | Cases | Below | At | Above |
|---|---|---:|---:|---:|
| Username minimum | REG-01–03 | 2 | 3 | 4 |
| Username maximum | REG-04–06 | 19 | 20 | 21 |
| Password maximum | REG-11–13 | 7 | 8 | 9 |
| Password minimum | REG-14–16 | 11 | 12 | 13 |

No password can meet both the 12-character minimum and 8-character maximum. The Run 3 requirement analysis explicitly blocked successful registration testing until clarification and retained both limits without inventing a resolution. Run 3 omitted the separate blocked registration case included as REG-25 in Runs 1 and 2. The seven positive results cover individual fields only.

REG-09 supplies `@example.com`. The domain is present and the local part before @ is empty. The expected format failure is correct regardless of the label. Question 4 explicitly asks whether email is mandatory. REG-22 clears Email and correctly leaves the result pending clarification.

## Clarification questions

The Run 3 response included these ten questions outside the JSON array.

1. What are the correct minimum and maximum password lengths?
2. Is Username mandatory?
3. Which characters are permitted in a username?
4. Is Email mandatory?
5. Which email format rules must be supported?
6. What are the minimum and maximum email lengths?
7. Is Password mandatory?
8. Are there any password complexity requirements?
9. Is Confirm Password mandatory?
10. Does Confirm Password inherit the password length limits?

## Consistency and prior observations

| Run | Cases | Positive / negative / pending | Separate blocked cases | Questions | Email mandatory question | Result |
|---|---:|---|---:|---:|---|---|
| [1](SK-05-run1-review.md) | 25 | 7 / 13 / 4 | 1 | 11 | Q3 | PASS |
| [2](SK-05-run2-review.md) | 25 | 7 / 13 / 4 | 1 | 12 | Q4 | PASS |
| 3 | 24 | 7 / 13 / 4 | 0 | 10 | Q4 | PASS |

The [Run 1](SK-05-run1.json) and [Run 2](SK-05-run2.json) hashes matched their respective PASS reviews. Each contained 175 non-empty required values. All three archives passed `validate_output.py`. Each run identified the contradiction, blocked successful registration, tested the missing local part and left REG-22 pending. All three asked whether email is mandatory, so the [v1.1 omission](../v1.1/SK-05-review.md) did not recur.

Runs 1 and 2 flagged the distinction between mandatory status and password matching in REG-23 and REG-24. Run 1 retained the other password value. Run 2 needed to specify it. Run 3 clears both fields in REG-23 and only confirmation in REG-24. In REG-24 the retained password differs from blank confirmation, so matching fails if evaluated. Only mandatory status remains pending. Validation order and error messages are unspecified.

Run 2 also flagged that a blocked submission alone could mask a consent failure in REG-20. Run 3 explicitly identifies failed consent when Terms are unchecked.
