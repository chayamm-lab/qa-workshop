# SK-03 — Boundary Value Analysis

**Review PASS · Validator PASS · 17/12/2026**

The password must contain at least 8 characters.

## Clarification Questions

| Field | Missing Requirement | Clarification Question |
|---|---|---|
| Password | Maximum length | What is the maximum allowed password length? |
| Password | Mandatory field | Is the password field required? |
| Password | Character complexity | Are uppercase letters, lowercase letters, numbers or special characters required? |
| Password | Whitespace | Are spaces allowed and counted toward password length? |
| Password | Allowed characters | Are there any character restrictions? |
| Password | Error message | What error message should appear when the password is too short? |
| Password | Validation timing | When should password validation occur? |

## Review findings

The [generated output](SK-03.json) contains 4 cases. PW-01 and PW-02 are negative (1 and 7 characters). PW-03 and PW-04 are positive (8 and 9 characters). The cases correctly cover the values immediately below, at and immediately above the minimum.

The response explicitly asked about the missing maximum length and did not ask about the defined minimum. Expected results address only minimum length. No undocumented restrictions were invented.

## Validation and evidence

The default Python launchers were inaccessible. The updated v1.1 skill permits an alternative interpreter. Python 3.15 validated both the original output and the evidence copy.

```powershell
& "$env:LOCALAPPDATA\Python\pythoncore-3.15-64\python.exe" .agents/skills/qa-test-designer/scripts/validate_output.py generated_test_cases.json
```

Both runs returned `All test cases passed validation.`

`generated_test_cases.json` and `evaluations/evidence/v1.1/SK-03.json` had identical SHA-256 hashes.

`20E5D633F62A4F92A2A6D8E457E13A2103526EAA2D582B47BBCCA8A28182E2D7`
