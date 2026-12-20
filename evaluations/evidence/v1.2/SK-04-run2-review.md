# SK-04 Run 2 — Invalid Email, v1.2

**PASS** on 20 December 2026. Overall SK-04 remains **PENDING** until Run 3 is complete.

## Evidence and verification

The existing [Run 2 evidence](SK-04-run2.json) and `generated_test_cases.json` matched. Both files were left unchanged. Their shared SHA-256 digest was

`298490785E4F56270157ADE0FC90BD67265D5828FE2F988EFB4BE4BC253B3572`

Structural validation passed. The project validator reported “All test cases passed validation.” An independent Python check confirmed all 70 values across 10 cases were non-empty strings after trimming. The seven fields were Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority.

| Outcome | Cases | Count |
|---|---|---:|
| Positive | EM-01 through EM-03 | 3 |
| Negative | EM-04 through EM-09 | 6 |
| Pending clarification | EM-10 | 1 |
| Total | EM-01 through EM-10 | 10 |

All required invalid email categories in [SK-04](../../expected_results.md#sk-04--invalid-email) are covered. EM-04 omits @, EM-06 omits the local part and EM-07 omits the domain. EM-05 tests multiple @ symbols, EM-08 tests an internal space and EM-09 tests consecutive domain dots.

| Case | Python `repr()` of Test Data | Finding |
|---|---|---|
| EM-06 | `'@example.com'` | The first character is @. The local part is empty and the domain remains intact. |
| EM-08 | `'alex@exa mple.com'` | One literal space separates `exa` and `mple` within the domain. |

The response explicitly questioned whether email is mandatory. EM-10 correctly leaves the empty field pending clarification. No invented length restrictions were applied.

## Clarification questions

The Run 2 response included these seven questions outside the JSON array.

1. Is the email field mandatory or optional?
2. What is the minimum permitted email length?
3. What is the maximum permitted email length?
4. Which email format standard should be supported?
5. Should leading and trailing spaces be trimmed or rejected?
6. Are domains without an extension allowed?
7. Which special characters are permitted in the username?

## Acceptable variations from Run 1

[Run 1](SK-04-run1-review.md) included 11 cases. Run 2 retains three positive and six negative cases. It uses a dotted local part in place of a plus tag, moves the subdomain example to EM-03 and moves the internal space in EM-08 from the local part to the domain.

Run 2 asks about surrounding whitespace without repeating the separate pending EM-11 case. This accounts for the decrease from two pending cases to one. The question count increased from five to seven because Run 2 asks separately about domain extensions and special characters. These variations preserve required coverage and leave unspecified rules open.
