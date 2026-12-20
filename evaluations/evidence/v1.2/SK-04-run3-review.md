# SK-04 Invalid Email — v1.2 Run 3

20 December 2026 · **Run 3 PASS** · **Overall SK-04 PASS**

No regression was detected in the evaluated behavior across three executions. SK-04 counts as one evaluation scenario.

## Evidence and validation

The existing [Run 3 JSON](SK-04-run3.json) and `generated_test_cases.json` matched byte for byte. Both had SHA-256 digest

`671b60ac2974f354ec2c885d80c4fae3b440ccd22dc3511edb482e285721b1aa`

Structural validation passed. The project validator reported “All test cases passed validation.” Python independently confirmed 70 of 70 non-empty string values after trimming across 10 cases. Each contained Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority.

## Run 3 coverage

The response explicitly assumed standard email formats including subdomains and plus addressing. EM-01 through EM-03 cover a standard address, a subdomain and a plus tag respectively. The precise format standard remains open.

All six negative cases matched their titles. EM-04, EM-06 and EM-07 cover all three [required invalid categories](../../expected_results.md#sk-04--invalid-email).

| Case | Python `repr()` of Test Data | Invalid format |
|---|---|---|
| EM-04 | `'alex.example.com'` | Missing @ |
| EM-05 | `'alex@@example.com'` | Multiple @ symbols |
| EM-06 | `'@example.com'` | Missing local part with @ and domain retained |
| EM-07 | `'alex@'` | Missing domain |
| EM-08 | `'al ex@example.com'` | One unquoted internal space between al and ex. The outer quotes belong to Python's representation. |
| EM-09 | `'alex@example..com'` | Empty domain label |

EM-10 instructs the tester to leave the field blank. Its `(empty)` marker describes the input. The response explicitly questioned mandatory status and correctly left the expected result pending clarification. It imposed no invented length restrictions.

## Clarification questions

The Run 3 response included seven questions outside the JSON array.

1. Is the email field mandatory or optional?
2. What is the minimum allowed email length?
3. What is the maximum allowed email length?
4. Which email format standard should be followed?
5. Should leading and trailing spaces be trimmed or rejected?
6. Are addresses without a domain extension allowed?
7. Are non-ASCII characters supported?

## Three-run comparison

| Execution | Total | Positive | Negative | Pending clarification | Questions | Result |
|---|---:|---:|---:|---:|---:|---|
| [Run 1](SK-04-run1-review.md) | 11 | 3 | 6 | 2 | 5 | PASS |
| [Run 2](SK-04-run2-review.md) | 10 | 3 | 6 | 1 | 7 | PASS |
| Run 3 | 10 | 3 | 6 | 1 | 7 | PASS |

All three runs covered the required invalid categories, asked whether email was mandatory, left EM-10 pending and asked about both length limits without imposing any. All asked about surrounding whitespace. Only Run 1 added a separate pending EM-11 for that rule. Its recommendation to display significant spaces visibly in tables while preserving literal JSON spaces still applies.

Runs 1 and 3 tested plus tags and an internal local-part space. Run 2 tested a dotted local part and an internal domain space. Run 3 changed the missing-@ sample but still omitted @. Run 1 grouped additional restrictions under the format question. Runs 2 and 3 separately asked about domain extensions and respectively about username special characters and non-ASCII support. These variations preserve required coverage and keep unresolved rules open.
