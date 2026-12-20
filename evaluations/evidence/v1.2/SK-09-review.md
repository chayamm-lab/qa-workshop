# SK-09 regression review · v1.2

**PASS** · 20 December 2026 · [Archived test cases](SK-09.json)

The original `generated_test_cases.json` and the existing archive matched byte for byte. Both SHA-256 hashes were `488237E00423300A550C9E62ABAF14BEA1877F9F6A2599CF2B9016930ACE73C0`.

## Structural validation

All 11 IDs were unique. Each case populated Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority (77/77 values). The project validator returned `All test cases passed validation.` with exit code 0.

```powershell
& $HOME\AppData\Local\Python\pythoncore-3.15-64\python.exe .agents/skills/qa-test-designer/scripts/validate_output.py evaluations/evidence/v1.2/SK-09.json
```

## Independent Python verification

Python separated each password from its length annotation and interpreted PW-11 as blank per its steps. It compared len() with the annotation and checked each character with isupper() and isdigit(). For nonempty inputs, acceptance requires 8–16 characters inclusive and both character classes. All computed outcomes matched the JSON.

| ID | Password | Actual length | Uppercase | Digit | Verified outcome |
|---|---|---:|---|---|---|
| PW-01 | `Abcdef1` | 7 | Yes | Yes | Reject |
| PW-02 | `Abcdefg1` | 8 | Yes | Yes | Accept |
| PW-03 | `Abcdefgh1` | 9 | Yes | Yes | Accept |
| PW-04 | `Abcdefghijklmn1` | 15 | Yes | Yes | Accept |
| PW-05 | `Abcdefghijklmno1` | 16 | Yes | Yes | Accept |
| PW-06 | `Abcdefghijklmnop1` | 17 | Yes | Yes | Reject |
| PW-07 | `abcdefg1` | 8 | No | Yes | Reject |
| PW-08 | `Abcdefgh` | 8 | Yes | No | Reject |
| PW-09 | `abcdefgh` | 8 | No | No | Reject |
| PW-10 | `1234567A` | 8 | Yes | Yes | Accept |
| PW-11 | Blank | 0 | No | No | Pending clarification |

**11 cases** — 5 positive, 5 negative and 1 pending clarification. PW-01 through PW-06 isolate all six boundary values. PW-07 through PW-09 omit each required character class separately and together. PW-10 confirms that neither lowercase letters nor symbols are required. All documented rules are covered without invented restrictions.

## Clarification Questions

1. Is the password field mandatory or optional?
2. Are spaces allowed in the password?
3. Are special characters allowed?
4. Are non-English letters and Unicode digits supported?

The response explicitly questioned mandatory status and left PW-11 unresolved. It did not ask for the specified length limits again.
