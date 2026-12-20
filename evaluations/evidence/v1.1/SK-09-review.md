# SK-09 regression testing

**Review — PASS** · **Structural validator — PASS**

The [saved output](SK-09.json) contains 12 cases with 7 positive and 5 negative expected results.

## Review findings

- PW-1 through PW-6 isolate length. Each password contains an uppercase letter and a digit. The expected results reject 7 and 17 characters and accept 8, 9, 15 and 16.
- PW-7 and PW-8 isolate a missing uppercase letter and a missing digit respectively. PW-9 omits both. All three expect rejection.
- PW-10 through PW-12 accept an uppercase letter at the end, a password without lowercase letters, and multiple uppercase letters and digits. The cases introduce no undocumented restrictions.
- All four questions address unspecified behavior. Structural validation passed.

## Clarification questions

1. Are special characters allowed?
2. Are spaces allowed within the password?
3. Are non-English uppercase letters and Unicode digits accepted?
4. What error message should appear when validation fails?

## Evidence integrity

`generated_test_cases.json` and `SK-09.json` had identical SHA-256 hashes at the time of copying.

`A4FDBD2CCF8885652C04E040ED45373D05B33D5AA67D88D5D169417818406E7C`
