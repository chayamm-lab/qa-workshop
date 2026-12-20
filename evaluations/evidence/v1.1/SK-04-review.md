# SK-04 review — Invalid Email

**Evaluation PASS** · **Validator PASS**

## Review findings

- The [saved output](SK-04.json) contains 8 test cases, 2 positive and 6 negative.
- All 56 required values were present and non-empty. Each case includes its own Preconditions field.
- EM-05 contains exactly `"@example.com"` in Test Data, leaving the local part empty.
- Question 1 explicitly asks whether email is mandatory. Questions 2 and 3 ask for both length limits. The cases impose no undocumented length restrictions.
- The source `generated_test_cases.json` and evidence copy shared SHA-256 `82861d04cadf41fa9a00b8793cd0c3ed5385b318dc1d8dcd3a042c91361aa30d` at capture.

## Clarification questions (10)

1. Is the email field required?
2. What is the minimum allowed email length?
3. What is the maximum allowed email length?
4. Which email format standard should be followed?
5. Are special characters such as `+` and `'` supported?
6. Should leading and trailing spaces be trimmed or rejected?
7. Are particular domains or domain extensions restricted?
8. Are international email addresses supported?
9. What error message should appear for an invalid email?
10. When should email validation occur?
