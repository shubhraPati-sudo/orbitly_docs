# Review history: Orbitly CRM page and `draft-source-page` skill

| | |
| --- | --- |
| **Reviewer and decision maker** | [Shubhra Pati](https://github.com/shubhraPati-sudo) |
| **Drafting and implementation** | Claude Code, under the reviewer's direction |
| **Review period** | From 2026-12-31 (UTC) |

This document records how the skill and the Orbitly CRM page developed through successive reviews. Each entry summarizes the reviewer's direction, the resulting changes, and the supporting evidence.

## Summary

| Iteration | Reviewer's direction | Outcome |
| --- | --- | --- |
| 0 | Provided the assignment brief and source inputs | Initial skill, test results, and page |
| 1 | Established three drafting requirements | Skill updated and rerun; page redrafted |
| 2 | Defined eight content quality criteria | Page revised, and FAQs added |
| 3 | Rejected a change that weakened the publish check | Open questions reinstated on the page |
| 4 | Required a stricter publish check | Check now depends on recorded answers |
| 5 | Requested an assessment against the assignment brief, and prioritized the corrections | Actual outputs added to the report; unsupported FAQ text removed |
| 6 | Requested keyword metadata | 25 search terms added to the page |
| 7 | Requested an accordion layout for the FAQs | All 12 FAQs converted to expandable sections |

## Iteration 1: Drafting requirements

**Direction:** The reviewer established three requirements for the page and the list of questions:

1. Flag vague phrasing, unsupported information, and assumptions for confirmation.
2. Align the draft strictly with the inputs, and flag every discrepancy.
3. Confirm whether the feature is generally available, in beta, or in Early Access, and whether it requires additional prerequisites.

**Changes:** The skill compares each sentence with the inputs, and lists discrepancies and statements to confirm. It asks about the release stage whenever the inputs do not specify one. The validation script rejects vague terms and unsupported release stages.

**Effect on the page:** The release stage, the Enterprise plan requirement, and the standard Hevo steps were flagged for confirmation. Details that the inputs do not support were removed, such as an OAuth login step.

**Commits:** Skill update [`518de8e`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/518de8e47da61e9719791c49b58c2e11c9757e5a), unedited draft [`44f98b2`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/44f98b21e82da100d29ab536180431a2142e900d), page edits [`6fb8184`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/6fb8184b957c813ce2aa2503343588a0749301b1)

**Details:** [Skill review log](skill-review-log.md), Review 1

## Iteration 2: Content quality criteria

**Direction:** The reviewer defined eight criteria: professional tone, actionable instructions, precise terminology, search discoverability, accurate links, comprehensive FAQs, clear navigation without promotional language, and complete sentences.

**Changes:** The page was revised against each criterion. The revision added FAQs, tested links, and a search title and description. It removed vague pronouns and visible placeholders.

**Commits:** [`1f7670a`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/1f7670a511913ae9611a7d3d36a88191f128ab63), [`bbb01c1`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/bbb01c1523b598c34e222ffeba3d19667209abe4)

**Details:** [Content review log](content-review-log.md), which lists each criterion with examples

## Iteration 3: Publish check upheld

**Issue:** To remove placeholders, Claude Code moved eight unanswered questions from the page to a separate file. As a result, the page passed the publish check before engineering had answered the questions.

**Direction:** The reviewer rejected the change because it bypassed the control that prevents premature publication, and required the open questions to remain on the page.

**Changes:** The eight questions were reinstated. Four FAQ statements that required confirmation were flagged in the same way.

**Commit:** [`c55da93`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/c55da937b9c36dfbccecb5a580129bde7a821726)

**Details:** [Content review log](content-review-log.md), "Follow-up decision"

## Iteration 4: Stricter publish check

**Direction:** The reviewer required a stricter check, and a consolidated record of all reviews.

**Changes:** Each question has an ID, a status, and a recorded answer. The publish check fails if a blocking question is open, if its comment is missing from the page, or if the inputs contain gaps.

**Evidence:** All question comments were deliberately removed from a new draft to reproduce the issue from Iteration 3. The previous check passed the draft. The revised check rejected it with eight errors.

**Commit:** [`18fcc5d`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/18fcc5dd8e4dac7a7b7f0074fe3aa8f1b3a5052c)

**Details:** [Skill review log](skill-review-log.md), Review 2

## Iteration 5: Assessment against the assignment brief

**Direction:** The reviewer requested an assessment of the work against the assignment brief, and selected two gaps for correction.

**Findings and changes:**

- The Parts 3 and 5 document linked to the actual outputs without showing them. The document now presents the output and validation results for Inputs A, B, and C.
- Four FAQ statements extended beyond the inputs. The statements were removed or replaced with information from the engineering ticket. The related questions remain on record.

**Commits:** [`6b8d73c`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/6b8d73c211c7505e524a79717a52f058484e532b), [`382ab0b`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/382ab0bd8098e65709e73fcb7e8adeb70b79218a)

**Details:** [Parts 3 and 5](parts-3-and-5.md), and [content review log](content-review-log.md), "Final check against the assignment brief"

## Iteration 6: Keyword metadata

**Direction:** The reviewer requested a keywords section after the page description to improve searchability.

**Changes:** The page metadata includes 25 search terms. Each term corresponds to a topic that the page covers.

**Limitation:** Google does not use keyword metadata for ranking. The keywords support documentation site searches that index the field. The title, description, headings, and FAQs also contain the main search terms.

**Commit:** [`a4dd3a3`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/a4dd3a3f7cc00377df619bdefe68a2cd9e86e14e)

**Details:** [Content review log](content-review-log.md), comment 4

## Iteration 7: FAQ accordion

**Direction:** The reviewer requested an accordion layout for the FAQs.

**Changes:** Each of the 12 questions is an expandable section, and the answer is collapsed by default. The three topic headings remain visible, and the answers are unchanged.

**Details:** [Content review log](content-review-log.md), comment 7

## Current status

| Item | Status |
| --- | --- |
| Draft check | Passes |
| Publish check | Fails, as intended, until engineering answers the eight blocking [open questions](open-questions.md) |
| Manual review | Still required. The script verifies the drafting requirements only in part, and the content quality criteria are not part of the skill. |
