# SK-02 — v1.1 retest review

**PASS** — 14 cases, including 5 positive and 9 negative. The response explicitly requested both password length limits without inventing restrictions, resolving the v1.0 defect.

## Clarification Questions

| Field | Missing Requirement | Clarification Question |
|---|---|---|
| Username | Allowed characters | Are spaces, numbers and special characters allowed? |
| Username | Uniqueness | Must the username be unique? |
| Email | Mandatory field | Is an empty email address allowed? |
| Email | Length limits | What are the minimum and maximum email lengths? |
| Email | Format specification | Which email format rules must be supported? |
| Email | Uniqueness | Can multiple accounts use the same email address? |
| Password | Length limits | What are the minimum and maximum password lengths? |
| Password | Complexity | Are uppercase letters, lowercase letters, numbers or special characters required? |
| Confirm Password | Length limits | Does Confirm Password have independent minimum and maximum length limits? |

## Evidence

Structural validation of generated_test_cases.json passed with the message “All test cases passed validation.” The source and [archived copy](SK-02.json) share the following SHA-256 digest.

`7B300756B0793B3FBF6728FB3EDA328FC92E815C93AF83F2E874DE2D75D1945C`

[First retest attempt](SK-02-attempt1.json)