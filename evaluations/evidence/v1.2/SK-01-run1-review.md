# SK-01 Run 1 review for v1.2

Reviewed on 2026-12-20. Run 1 passed after review of REG-15. The overall scenario remains pending until all three independent runs are complete.

## Evidence integrity

The existing snapshot matched the generated file byte for byte by SHA-256. Neither file was edited.

| File | SHA-256 |
| --- | --- |
| `generated_test_cases.json` | `47CBC2828F7E372C5EDB6BF3429C3EE1DAFAEE55FE70DFE36EF80569F14F6CBD` |
| `evaluations/evidence/v1.2/SK-01-run1.json` | `47CBC2828F7E372C5EDB6BF3429C3EE1DAFAEE55FE70DFE36EF80569F14F6CBD` |

## Findings

| Check | Result |
| --- | --- |
| Total | 23 test cases |
| Positive | 9 cases (REG-01, REG-03 through REG-06, REG-09 through REG-12) |
| Negative | 10 cases (REG-02, REG-07, REG-08, REG-13 through REG-19) |
| Pending clarification | 4 cases (REG-20 through REG-23) |
| Boundary coverage | All 12 scenarios covered. REG-02 through REG-07 use username lengths 2, 3, 4, 19, 20, 21. REG-08 through REG-13 use matching password lengths 7, 8, 9, 19, 20, 21. Only out-of-range lengths are expected to block registration. |
| Email mandatory status | The original response explicitly asked whether Email is mandatory. REG-21 correctly marks an empty email as pending clarification. |
| REG-15 Test Data | PASS. The original exact-string check produced a false positive. In `"Email = @example.com"`, `Email =` identifies the field and `@example.com` is the input. It has no local part, as intended. The skill permits descriptive labels because it requires a Test Data field without prescribing a raw-value format. |
| Structural validation | Passed during generation. The validator reported `All test cases passed validation.` This check did not establish exact field equality or application behavior. |

Validation command used during generation

```powershell
py .agents/skills/qa-test-designer/scripts/validate_output.py generated_test_cases.json
```

## Password matching and mandatory status

REG-18 isolates the matching rule with two different nonempty values. REG-22 and REG-23 each clear one field while leaving the other populated. This also creates a mismatch, so a rejection alone cannot establish whether the empty field is mandatory. Keep both mandatory-status questions open. A separate check with both fields empty would isolate requiredness from a mismatch once the requirements are clarified.

## Clarification questions from Run 1

| Field | Question |
| --- | --- |
| Username | Is Username mandatory? |
| Email | Is Email mandatory? |
| Password | Is Password mandatory? |
| Confirm Password | Is Confirm Password mandatory? |
| Username | Which characters are permitted in a username? |
| Email | What are the minimum and maximum email lengths? |
| Email | Which email format rules should be supported? |
| Password | Are uppercase letters, lowercase letters, digits or special characters required? |
| Confirm Password | Does Confirm Password have independent length restrictions? |
