# SK-07 consistency review · v1.2

**PASS** · 20/12/2026 · Two executions count as one evaluation scenario.

## Independent evidence checks

| Check | [Run 1](SK-07-run1.json) | [Run 2](SK-07-run2.json) |
|---|---|---|
| Test cases | 11 | 11 |
| Structural validation | PASS, 77 of 77 required values populated | PASS, 77 of 77 required values populated |
| Positive | 5, BA-02 through BA-06 | 5, BA-02 through BA-06 |
| Negative | 5, BA-01 and BA-07 through BA-10 | 5, BA-01 and BA-07 through BA-10 |
| Pending clarification | 1, BA-11 (blank) | 1, BA-11 (blank) |
| Accepted boundary lengths | 4, 5, 19, 20 digits | 4, 5, 19, 20 digits |
| Rejected boundary lengths | 3 and 21 digits | 3 and 21 digits |
| Rejected letters, special character and space | `12aB34`, `12-34`, `12 34` | `12A34`, `12-34`, `12 34` |
| Leading zero preserved as a string | BA-02, `0123` | BA-04, `0123456789` |

Both responses explicitly asked whether the bank account number was mandatory, as confirmed by the evaluator. Both JSON files record the unresolved outcome for BA-11.

## Test Isolation

Run 1 combined the four-digit minimum and a leading zero in BA-02. A failure would leave the cause unclear. Run 2 used `1234` for BA-02 and moved the leading zero to the ten-digit BA-04, replacing `1234567890`. This separates the two checks while retaining coverage.

## Acceptable differences

Run 2 raised BA-03 and BA-05 from Medium to High and lowered BA-10 from High to Medium. Titles, preconditions and steps differed in wording. BA-11 used `(empty)` and `Leave blank` to describe the same action. BA-08 used mixed-case letters in Run 1 and one uppercase letter in Run 2. These differences preserved the required coverage and all expected outcomes.

## Verification record

The project validator checked Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority for non-empty values. Each command returned `All test cases passed validation.` with exit code 0.

```powershell
py .agents/skills/qa-test-designer/scripts/validate_output.py evaluations/evidence/v1.2/SK-07-run1.json
py .agents/skills/qa-test-designer/scripts/validate_output.py evaluations/evidence/v1.2/SK-07-run2.json
```

SHA-256 matched for `SK-07-run2.json` and the project root's `generated_test_cases.json` at review time.

`957F77C929E1612A3AFA2F7FE011884A2F23CB8C9610F0073C0919633BA947B5`
