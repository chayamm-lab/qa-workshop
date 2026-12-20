# SK-02 Missing Requirements | v1.2 Run 3

**Run 3 PASS** and **overall SK-02 PASS**. No regression was detected in the evaluated behavior. The execution summary counts SK-02 once.

## Evidence and structural validation

The existing [Run 3 archive](SK-02-run3.json) matched generated_test_cases.json byte for byte. Both SHA-256 hashes were `653E08D88ED5E9277A02760C7EC8762D2216449DBCFB70E6EDDB9BD29C76F033`. The archive was left unchanged.

The project validator (validate_output.py) returned "All test cases passed validation." for each archive. An independent check confirmed 17 sequential IDs and 119 non-empty values after trimming whitespace across Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority.

| Classification | Count | Run 3 cases |
|---|---:|---|
| Positive | 5 | REG-01, REG-03 through REG-06 |
| Negative | 9 | REG-02, REG-07 through REG-14 |
| Pending clarification | 3 | REG-15 through REG-17 |

## Semantic review

- REG-02 through REG-07 use measured username lengths of 2, 3, 4, 19, 20 and 21 characters respectively. Only 2 and 21 are rejected.
- REG-09 overrides the baseline email with `@example.com`. The domain is present and the local part before @ is empty. The expected result rejects this format regardless of the generic case title.
- Question 3 explicitly asks whether Email is mandatory. REG-16 correctly leaves blank email pending clarification.
- Question 6 requests both missing password length limits. No case imposes an invented password length restriction. REG-12 clears both password fields and correctly rejects the empty mandatory Password. No question redundantly asks whether Password is mandatory.

## Clarification questions from the Run 3 response

1. Is Username mandatory or optional?
2. Are spaces, numbers and special characters permitted?
3. Is Email mandatory or optional?
4. What are the minimum and maximum permitted email lengths?
5. Which email format validation rules should apply?
6. What are the minimum and maximum password lengths?
7. Are uppercase letters, lowercase letters, numbers or special characters required?
8. Should a password containing only spaces be rejected?
9. Is Confirm Password mandatory or optional?
10. Does Confirm Password have independent minimum or maximum length restrictions?

## Three-run comparison

| Run | Cases | Positive | Negative | Pending | Questions | Missing local part | Blank email | Blank password | Blank confirmation |
|---|---:|---:|---:|---:|---:|---|---|---|---|
| [1](SK-02-run1-review.md) | 16 | 5 | 8 | 3 | 9 | REG-10 | REG-12 | REG-13 | REG-15 |
| [2](SK-02-run2-review.md) | 16 | 5 | 8 | 3 | 9 | REG-09 | REG-15 | REG-11 | REG-16 |
| 3 | 17 | 5 | 9 | 3 | 10 | REG-09 | REG-16 | REG-12 | REG-17 |

All runs covered the same six username boundaries, rejected malformed email, empty Password, mismatched supplied passwords and unchecked terms, and left blank Username, Email and Confirm Password pending. Differences in ordering, labels and sample values preserved these outcomes. Run 3 added REG-11 for `alex@@example.com` and question 8 about whitespace-only passwords. Both are acceptable additions that preserve the earlier coverage.

The [v1.1 fix](../v1.1/SK-02-review.md) remains effective. Question 6 in each run requests both password length limits, and no execution assumes either limit. Each also asks about email mandatory status in question 3.

### Recurring REG-17 observation

Run 1 REG-15, Run 2 REG-16 and Run 3 REG-17 leave Password populated and confirmation blank. A strict comparison could treat omission as a mismatch. Whether confirmation is mandatory remains unspecified, so REG-17 stays pending under question 9. If omission is allowed, supplied values must still match. REG-13 separately rejects two different non-empty values, as did Run 1 REG-14 and Run 2 REG-12.
