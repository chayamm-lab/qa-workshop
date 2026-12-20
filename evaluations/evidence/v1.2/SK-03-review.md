# SK-03 regression review — Boundary Value Analysis

**v1.2 · 20 December 2026 · Result PASS · Validator PASS**

The requirement specifies a minimum of 8 characters. The [six generated cases](SK-03.json) meet the [SK-03 criteria](../../expected_results.md). Three are positive, two are negative and one is pending clarification.

| Case | Python length | Classification | Expected result |
|---|---:|---|---|
| PW-1 | 1 | Negative | Fails the minimum length check |
| PW-7 | 7 | Negative | Fails one character below the minimum |
| PW-8 | 8 | Positive | Passes at the minimum |
| PW-9 | 9 | Positive | Passes one character above the minimum |
| PW-16 | 16 | Positive | Passes the minimum length check |
| PW-0 | — | Pending clarification | Leave blank until mandatory status is clarified |

The 7, 8 and 9 character cases cover the boundary correctly. Positive results apply only to minimum length. The response asked for the maximum without treating 16 as a limit. It did not repeat the known minimum or invent restrictions. It explicitly asked whether the field is mandatory and correctly left the empty password outcome pending.

## Clarification questions from the generated response

1. Is the password field mandatory or optional?
2. What is the maximum permitted password length?
3. Are there any required or prohibited characters?
4. Are spaces allowed, and do they count toward the minimum length?
5. What error message should appear when the password is too short?

## Evidence checks

PowerShell Get-FileHash returned the same SHA-256 for `generated_test_cases.json` and the existing `evaluations/evidence/v1.2/SK-03.json`. The evidence was preserved in place.

`BF9940ED0A5B1D4A38CF23660FA2C050F412BA0A79BD3127BC225DC4E4A7EFDE`

Python confirmed all 42 of 42 values were non-empty after trimming whitespace. Each case had exactly seven fields (Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority). Python measured the five actual passwords with `len(row["Test Data"])`. PW-0 uses the instruction `Empty (0 characters)` to represent blank input.

Structural validation passed. The project validator reported “All test cases passed validation.”

```powershell
& "$env:LOCALAPPDATA\Python\pythoncore-3.15-64\python.exe" .agents/skills/qa-test-designer/scripts/validate_output.py evaluations/evidence/v1.2/SK-03.json
```
