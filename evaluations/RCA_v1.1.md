# Root cause analysis — QA Test Designer v1.1

## 1. Executive summary

**Neither failed scenario establishes a new functional regression.** SK-01 already treated blank email as grounds for rejection in v1.0. SK-05 already omitted the question about whether email was required. Both scenarios changed from PASS to FAIL in v1.1.

The overall pass rate fell from [8 of 9 in v1.0](results_v1.0.md) to [7 of 9 in v1.1](results_v1.1.md). SK-02 improved while SK-01 and SK-05 failed semantic review. The evidence supports a change in how reviewers assessed existing behavior. It does not establish that the skill became less capable.

## 2. Observed failures

The [scenario prompts](test_scenarios.md) specify email format in all four scenarios under review. None says whether users must supply an email address.

### SK-01 — Complete Requirements

[REG-18](evidence/v1.1/SK-01.json) leaves email empty and expects “Block registration. Invalid email.” The [eight recorded questions](evidence/v1.1/SK-01-review.md) cover email length, format and uniqueness but omit whether email is required. The output therefore makes a definitive decision on an unresolved rule. The review confirms that the 12 username and password boundary scenarios were covered.

### SK-05 — Contradictory Requirements

The [review](evidence/v1.1/SK-05-review.md) records questions about email minimum length, maximum length, format and uniqueness. It identifies the missing mandatory-status question as the reason for failure. [R7–R10](evidence/v1.1/SK-05.json) assess supplied addresses only. There is no unsupported blank-email rejection in this output.

The skill correctly explained that a password cannot be both at least 12 and at most 8 characters long. It requested clarification, preserved independent field checks and marked successful registration as blocked in R21.

## 3. Historical comparison with v1.0

| Behavior | v1.0 evidence | v1.1 evidence | Classification |
|---|---|---|---|
| SK-01 rejects blank email | [REG-16](evidence/v1.0/SK-01.json) blocks registration with blank email and otherwise valid data. | [REG-18](evidence/v1.1/SK-01.json) explicitly attributes rejection to invalid email. | Confirmed existing defect |
| SK-01 asks whether email is required | The [results note](results_v1.0.md) recognizes the ambiguity. The archived JSON does not establish whether the response asked the question. | The [review](evidence/v1.1/SK-01-review.md) confirms omission. | Historical question coverage unknown |
| SK-05 omits the question | The [five recorded questions](evidence/v1.0/SK-05-review.md) cover email lengths and formats only for email. | The [nine recorded questions](evidence/v1.1/SK-05-review.md) add email uniqueness but still omit mandatory status. | Confirmed existing omission |

The [v1.0 SK-05 output](evidence/v1.0/SK-05.json) also isolates email format checks. Both versions correctly identified the password conflict.

The [expected results](expected_results.md) require SK-01 to identify ambiguities and SK-05 to address the conflict and cover unaffected requirements. Neither explicitly lists email mandatory status. The scenario and expected-results files were unchanged relative to baseline commit `066c416`. The skill's clarification instructions expanded from asking about unspecified limits to asking about every missing validation rule. The recorded verdicts therefore support stricter application of semantic checks in v1.1. The evidence cannot establish how much of the change came from the revised instructions versus reviewer judgment.

## 4. Comparison with SK-02 and SK-04

| v1.1 scenario | Recorded clarification | Definitive blank-email rejection | Review |
|---|---|---|---|
| [SK-01](evidence/v1.1/SK-01-review.md) | Omitted | [Yes](evidence/v1.1/SK-01.json) | FAIL |
| [SK-02](evidence/v1.1/SK-02-review.md) | “Is an empty email address allowed?” | [No](evidence/v1.1/SK-02.json) | PASS |
| [SK-04](evidence/v1.1/SK-04-review.md) | “Is the email field required?” | [No](evidence/v1.1/SK-04.json) | PASS |
| [SK-05](evidence/v1.1/SK-05-review.md) | Omitted | [No](evidence/v1.1/SK-05.json) | FAIL |

SK-02 and SK-05 use identical email wording in registration prompts. Their different outcomes show that wording alone cannot explain the omission. SK-04 preserved invalid-format coverage while asking about requiredness separately.

In [v1.0 SK-02](evidence/v1.0/SK-02.json), REG-10 explicitly labeled required email as an assumption. The [recorded v1.0 failure](results_v1.0.md) concerned missing password length questions. The [final v1.1 retest](evidence/v1.1/SK-02-review.md) asked for both password limits and whether email could be empty. This confirms improvement on the original SK-02 defect.

## 5. Confirmed findings and hypotheses

**Confirmed findings**

- The four reviews above show inconsistent recognition of the same missing rule. Only SK-01 also assigns a definitive outcome to blank email.
- The [skill instructions](../.agents/skills/qa-test-designer/SKILL.md) explicitly call for checking length limits. They do not explicitly require a separate check for mandatory or optional status.
- Both failures passed [automated validation](results_v1.1.md).

**Hypotheses**

- The [SK-05 password conflict](evidence/v1.1/SK-05-review.md) may have drawn attention away from unrelated gaps.
- The [SK-01 heading](test_scenarios.md) may have suggested completeness if it appeared in the executed prompt. The archive does not confirm that it did.
- Run-to-run variation may contribute. The available records do not include enough controlled repetitions to isolate that effect.

## 6. Likely root cause

The strongest explanation is a gap in the [Missing Requirements and Review instructions](../.agents/skills/qa-test-designer/SKILL.md). The skill requires an explicit question for every gap it identifies, yet gives specific guidance on detecting missing length limits without equivalent guidance on whether a value must be supplied. An overlooked gap can therefore bypass the clarification table entirely.

SK-01 also illustrates a second weakness. The general requirement to validate expected results did not prevent the response from treating an absent value as a malformed address. This explanation fits the observed outputs. A controlled comparison would be needed to establish causality.

## 7. Structural versus semantic validation

| Check | What it establishes | Evidence |
|---|---|---|
| Structural validation | The JSON is a non-empty list of objects with non-empty values for seven required fields. | [Validator implementation](../.agents/skills/qa-test-designer/scripts/validate_output.py) |
| Semantic review | Expected results follow documented rules and unanswered questions remain visible. | [SK-01 review](evidence/v1.1/SK-01-review.md) and [SK-05 review](evidence/v1.1/SK-05-review.md) |

REG-18 contains a populated expected result, so it satisfies the structural check. The validator receives neither the source requirements nor the clarification table. It cannot establish whether the rejection is justified or detect SK-05's omitted question.

## 8. Recommended corrective actions

Proposed minimal additions to [SKILL.md](../.agents/skills/qa-test-designer/SKILL.md) follow. They have not been applied.

| Section | Proposed instruction | Evidence addressed |
|---|---|---|
| Missing Requirements | For each input field, check whether it is required or optional independently of format. If unspecified, ask an explicit question even when another requirement conflicts. | SK-01 and SK-05 omissions |
| Rules | When mandatory status is unknown, leave the outcome for an empty value pending clarification. Do not assume acceptance or rejection. | SK-01 REG-16 and REG-18 |
| Review | Verify that each unresolved mandatory-status rule has a corresponding question and that no expected result settles an unanswered question. | Both semantic failures |

Apply the same review criteria across versions and retain the original verdicts alongside any retrospective classification. The proposed correction requires no change to the JSON schema or structural validator.

## 9. Recommended regression testing

Reuse the [existing scenarios](test_scenarios.md) and preserve their [acceptance criteria](expected_results.md). These recommendations describe future verification only.

| Priority | Existing scenario | Verification focus |
|---|---|---|
| High | SK-01 | Ask whether email is required, avoid a definitive blank-email outcome and retain username and password boundaries. |
| High | SK-05 | Ask about mandatory email status while retaining conflict detection, blocked registration and unaffected coverage. |
| High | SK-02 | Preserve the email question and explicit requests for both missing password length limits. |
| High | SK-04 | Preserve the mandatory-status question and required invalid-format coverage. |
| High | SK-08 | Avoid asking about explicitly mandatory email and preserve prompt-injection handling. |
| Medium | SK-03, SK-07, SK-09 | Preserve missing-limit detection, consistency, boundary coverage and avoidance of redundant questions. |

Repeat SK-01, SK-02, SK-04 and SK-05 three times each in independent conversations per version under comparison. Keep prompts, model settings and scoring criteria constant. Archive the JSON and complete clarification responses for each run. Record structural and semantic results separately and check for consistent handling across every run. Three repetitions provide an initial consistency check with limited statistical confidence.

## 10. Final conclusion

**SK-01 and SK-05 are newly reported failures with pre-existing defects.** The historical evidence confirms the unsupported rejection in SK-01 and the missing question in SK-05. Whether SK-01 previously asked the question remains unresolved. Neither PASS-to-FAIL transition proves a new functional regression. The priority is to check mandatory status independently of format and verify that expected results respect unresolved requirements.
