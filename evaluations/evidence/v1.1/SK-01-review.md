# SK-01 — v1.1 registration review

**FAIL** · Structural validator **PASS**

The [generated cases](SK-01.json) include 9 positive and 12 negative cases, for 21 total. The 12 boundary scenarios cover username length (REG-02 through REG-07) and password length (REG-08 through REG-13).

## Clarification Questions

The response asked these eight questions.

| Field | Missing Requirement | Clarification Question |
|---|---|---|
| Username | Allowed characters | Are numbers, spaces and special characters allowed? |
| Username | Uniqueness | Must the username be unique? |
| Email | Length restrictions | What are the minimum and maximum email lengths? |
| Email | Format specification | Which email format validation standard should be applied? |
| Email | Uniqueness | Can an existing email address be registered again? |
| Password | Complexity | Are uppercase letters, lowercase letters, numbers or special characters required? |
| Password | Whitespace | Are spaces allowed in passwords? |
| Confirm Password | Case sensitivity | Must password matching be case-sensitive? |

## Review Findings

REG-18 leaves Email blank and expects “Block registration. Invalid email.” The requirement specifies email format but leaves mandatory status open. The skill should have asked **“Is the email field mandatory?”** and left the expected outcome pending clarification. Structural validation passed despite this unsupported assumption.

## Evidence Integrity

The SHA-256 hashes of `generated_test_cases.json` and `SK-01.json` matched at capture.

`AEA4E9815508C6B168540717258747AE27B2354545C0FCA5651DA386A43B6313`
