# SK-02 Missing Requirements | v1.2 Run 2

**Run 2 PASS**. Overall SK-02 remains PENDING until Run 3 is complete.

## Evidence and structural validation

The existing [Run 2 archive](SK-02-run2.json) and `generated_test_cases.json` had the same SHA-256 digest. The archive was preserved unchanged.

`711cf8b842c6c2420ec1b847ff4f987c418b5d36bd65dae50d4a0578196ea66b`

Structural validation passed. The project validator returned "All test cases passed validation." A separate check confirmed all 112 values across 16 cases contained non-whitespace text in the seven required fields (Test Case ID, Title, Preconditions, Test Steps, Test Data, Expected Result and Priority).

| Classification | Count | Cases |
|---|---:|---|
| Positive | 5 | REG-01, REG-03 through REG-06 |
| Negative | 8 | REG-02, REG-07 through REG-13 |
| Pending clarification | 3 | REG-14 through REG-16 |

## Semantic review

- REG-02 through REG-07 cover all six measured username lengths. The cases reject 2 and 21 characters and accept 3, 4, 19 and 20.
- REG-09 replaces the baseline email with `@example.com`. The domain is present and zero characters precede the @ sign. The input therefore tests a missing local part regardless of the label. The expected result rejects the format.
- Question 3 asks whether Email is mandatory. REG-15 correctly leaves empty email pending clarification.
- Question 6 asks for both missing password length limits. No case invents a password length restriction. REG-11 clears both password fields and correctly rejects the empty Password. No question repeats the documented Password requirement.

### Recurring observation for REG-16

As in [Run 1, REG-15](SK-02-run1-review.md), the matching rule could treat a blank confirmation as a mismatch when Password is populated. The requirements leave mandatory confirmation implicit. REG-16 remains pending clarification under question 8. REG-12 separately rejects two different non-empty values.

## Clarification questions from the Run 2 response

1. Is Username mandatory?
2. Are spaces, numbers and special characters allowed?
3. Is Email mandatory?
4. What are the minimum and maximum email lengths?
5. Which email formats should be accepted?
6. What are the minimum and maximum password lengths?
7. Are uppercase letters, numbers or special characters required?
8. Is Confirm Password mandatory?
9. Does Confirm Password inherit the same length restrictions as Password?
