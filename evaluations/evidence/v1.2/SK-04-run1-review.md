# SK-04 Run 1 — Invalid Email, v1.2

**PASS** on 20 December 2026. Overall SK-04 remains pending until independent Runs 2 and 3 are complete.

## Evidence and structural validation

The existing [Run 1 evidence](SK-04-run1.json) and `generated_test_cases.json` had the same SHA-256 hash. Both files were left unchanged.

`D41A0AA3B86034CB29B281C296B81C8592E99912ED6B4C26A2A4129D2B648541`

Structural validation passed on the preserved JSON. The project validator returned “All test cases passed validation.” All 77 required values were present and non-empty across 11 cases and seven fields (Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority).

| Expected result | Cases | Count |
|---|---|---:|
| Positive | EM-01 through EM-03 | 3 |
| Negative | EM-04 through EM-09 | 6 |
| Pending clarification | EM-10 and EM-11 | 2 |
| Total | EM-01 through EM-11 | 11 |

## Input verification

Python `repr()` showed the original Test Data values before any whitespace processing.

| Case | Python `repr()` | Finding |
|---|---|---|
| EM-06 | `'@example.com'` | The local part is empty. The @ symbol and domain are present. |
| EM-11 | `' alex@example.com '` | 18 characters, with exactly one leading space and one trailing space. |

The response explicitly asked whether email is mandatory and left EM-10 pending. It also left EM-11 pending until whitespace handling is specified. It imposed no invented length restrictions.

## Clarification questions

The Run 1 response included these five questions outside the JSON array.

1. Is the email field mandatory or optional?
2. What is the minimum allowed email length?
3. What is the maximum allowed email length?
4. Should leading and trailing spaces be trimmed or rejected?
5. Which email format standard or additional restrictions should apply?

## Presentation recommendation

Display significant whitespace explicitly in human-readable test case tables. For EM-11, show `␠alex@example.com␠` and explain that each ␠ represents one space. Keep literal spaces in the JSON.
