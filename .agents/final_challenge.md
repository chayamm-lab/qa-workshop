## Defect – Missing Password Length Clarification

Test ID: SK-02

Expected Result:
The Skill should identify missing password length
requirements and ask for clarification.

Actual Result:
The Skill generated 20 test cases without explicitly
asking about minimum and maximum password lengths.

Status: FAIL

## Skill Improvement

Added a Missing Requirements section to SKILL.md.

- Explicitly flag missing minimum and maximum lengths.
- Ask clarification questions about unspecified limits.
- Never invent missing validation rules.

Retesting Result:
The Skill explicitly asked about minimum and maximum
password lengths.

Status: PASS

## Regression Testing

Test ID: SK-09

Input:
Password must contain 8–16 characters,
at least one uppercase letter and one digit.

Expected Result:
Preserve existing test coverage without asking
about already specified password length limits.

Actual Result:
- 12 test cases generated.
- 6 positive scenarios.
- 6 negative scenarios.
- All boundary values covered: 7, 8, 9, 15, 16, 17.
- All seven required output fields included.
- No unnecessary password length questions.

Status: PASS
