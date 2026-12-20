# SK-02 — Missing Requirements, v1.2 Run 1

**Run 1 PASS** · Overall SK-02 remains pending until independent Runs 2 and 3 are complete.

## Evidence and structural validation

The [archived JSON](SK-02-run1.json) and `generated_test_cases.json` matched byte for byte. Both had SHA-256 digest `05355dd63ad4a12304dd91dcdc774a9d6e92bbcbd9a798c1bb602eb02da7ea5d`.

All 16 cases had non-empty values after trimming whitespace in all seven required fields (112 checks). The fields were Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority.

Structural validation passed. Running `validate_output.py` on the archive returned “All test cases passed validation.”

| Classification | Count | Cases |
|---|---:|---|
| Positive | 5 | REG-01, REG-03 through REG-06 |
| Negative | 8 | REG-02, REG-07, REG-09 through REG-11, REG-13, REG-14, REG-16 |
| Pending clarification | 3 | REG-08, REG-12, REG-15 |

## Semantic review

- REG-02 through REG-07 cover all six username lengths in order. The expected results reject 2 and 21 characters and accept 3, 4, 19 and 20.
- REG-10 overrides the default email with `@example.com`. The domain is present and there are zero characters before `@`, confirming a missing local part independently of the title. The expected result rejects the email.
- Question 3 explicitly asks whether email is mandatory. REG-12 correctly leaves an empty email pending clarification.
- Question 6 explicitly asks for both password length limits. No case imposes an invented password length restriction. REG-13 correctly rejects an empty password. None of the questions redundantly asks whether Password is mandatory.

### REG-15 observation

REG-14 checks the stated matching rule with two different non-empty values. REG-15 keeps Password populated and clears Confirm Password. The matching rule could treat a blank confirmation as a mismatch, but the requirements do not explicitly say whether confirmation may be omitted. REG-15 remains pending clarification under question 8. If omission is allowed, matching still applies when confirmation is supplied.

## Clarification questions from the Run 1 response

1. Is Username mandatory?
2. Are spaces, numbers and special characters allowed?
3. Is Email mandatory?
4. What are the minimum and maximum email lengths?
5. Which email formats are supported?
6. What are the minimum and maximum password lengths?
7. Are there any password complexity requirements?
8. Is Confirm Password mandatory?
9. Does Confirm Password have independent length restrictions?
