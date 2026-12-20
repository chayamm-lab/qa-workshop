# SK-07 — Consistency testing

**PASS** under the [SK-07 criteria](../../expected_results.md#sk-07--consistency-testing), which allow different wording and case counts. Both saved runs meet the core requirements.

## Evidence comparison

| Evidence | Saved cases | Positive | Negative | Reported cases (positive / negative) | Validator |
|---|---:|---:|---:|---|---|
| [Run 1](SK-07-run1.json) | 11 | 4 | 7 | 12 (6 / 6) | PASS |
| [Run 2](SK-07-run2.json) | 12 | 6 | 6 | 12 (5 / 7) | PASS |

The saved counts use `Accept` and `Reject` in Expected Result. The reported first-run counts match the saved second run. The reported second-run counts match the project’s current `generated_test_cases.json` at review time. The comparison uses the two named evidence files.

The tester reported four clarification questions per execution. Neither JSON stores the questions, so the counts cannot be independently verified from these files.

## Verification

The project validator passed both files. All 23 cases contain nonempty Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority fields.

| Input length | Run 1 | Run 2 | Expected in both |
|---:|---|---|---|
| 3 | BA-01 | BA-1 | Reject |
| 4 | BA-02 | BA-2 | Accept |
| 5 | BA-03 | BA-3 | Accept |
| 19 | BA-04 | BA-5 | Accept |
| 20 | BA-05 | BA-6 | Accept |
| 21 | BA-06 | BA-7 | Reject |

All test data matched the case descriptions and the 4–20 digit rule. Both runs reject embedded letters (`12A34`), letters alone (`abcd`), a special character (`12-34`) and internal whitespace (`12 34`). Both accept leading zeros. Run 1 uses `01234` for its five-digit boundary, while Run 2 tests `0012` separately.

Run 1 also rejects `12.34`. Run 2 adds a valid ten-digit input. The letters-only case has Medium priority in Run 1 and High in Run 2. These differences in additional scenarios, priorities, ID formatting and wording are acceptable. Core coverage and expected behavior are consistent, with no unsupported restrictions.
