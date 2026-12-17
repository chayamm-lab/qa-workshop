# SK-05 review

## Requirement conflict

The password must contain at least 12 characters and at most 8 characters. No length satisfies both rules. Passwords of 8 characters or fewer fail the minimum, lengths from 9 through 11 fail both rules, and lengths of 12 or more fail the maximum.

Successful end-to-end registration is blocked until the limits are clarified. No replacement limits were assumed. The test cases assess username length, email format, password confirmation and consent independently.

## Clarification questions

1. What are the correct minimum and maximum password lengths?
2. Which username characters are permitted?
3. What are the minimum and maximum email lengths and supported formats?
4. Are there additional password complexity requirements?
5. Does Confirm Password have independent length restrictions?
