# SK-05 review — Contradictory Requirements

**Evaluation FAIL** · **Validator PASS**

## Review findings

- The [saved output](SK-05.json) contains 21 cases with 7 positive field validations, 13 negative validations and 1 blocked scenario.
- The response correctly identified that no password can contain at least 12 and at most 8 characters. It proposed no invented resolution and correctly marked successful registration (R21) as blocked.
- The response omitted “Is the email field mandatory?” A format rule alone leaves this question open. This omission repeats the [SK-01 ambiguity handling defect](../../results_v1.1.md#sk-01--unsupported-email-requirement-open) and caused the evaluation failure.
- The source `generated_test_cases.json` and evidence copy shared SHA-256 `a0cf465f40c6b376f44cdba7708b53bac84eab2275a06253e1a180d2656b5302` at capture.

## Clarification questions asked

| Field | Missing Requirement | Clarification Question |
|---|---|---|
| Password | Conflicting length limits | What are the correct minimum and maximum password lengths? |
| Password | Complexity rules | Are uppercase letters, lowercase letters, numbers or special characters required? |
| Username | Allowed characters | Which characters are permitted in a username? |
| Username | Uniqueness | Must usernames be unique? |
| Email | Minimum length | What is the minimum permitted email length? |
| Email | Maximum length | What is the maximum permitted email length? |
| Email | Format definition | Which email format standard should be followed? |
| Email | Uniqueness | Can an existing email address be reused? |
| Confirm Password | Length restrictions | Should Confirm Password inherit the password length restrictions? |
