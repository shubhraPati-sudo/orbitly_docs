# Review history: Orbitly CRM page and `draft-source-page` skill

| | |
| --- | --- |
| **Reviewer and decision maker** | [shubhraPati-sudo](https://github.com/shubhraPati-sudo) |
| **Drafting and edits** | Claude Code, from the reviewer's instructions |
| **Period** | 2026-12-31 to 2027-01-01 (UTC) |

This page summarizes how the skill and the page changed through review. Quotes are the reviewer's own words.

## At a glance

| Iteration | The reviewer's input | Outcome |
| --- | --- | --- |
| 0 | Gave the assignment brief and inputs | First version of the skill, test results, and page |
| 1 | Set three drafting rules | Skill updated and run again; page redrafted |
| 2 | Set eight content quality criteria | Page rewritten, with FAQs added |
| 3 | Rejected a change that defeated the publish check | Open questions restored in the page |
| 4 | Asked for a stricter check | A page can no longer pass because its question comments were removed |
| 5 | Checked the work against the assignment brief, and asked for two gaps to be fixed | Actual outputs added to the Parts 3 and 5 document; unsupported FAQ text removed |
| 6 | Asked for SEO keywords to improve searchability | 25 keywords added to the page metadata |

## Iteration 1: Drafting rules for the skill

**The reviewer asked for:**

> Any vague phrasing, made up information or guesses flag it for confirmation

> Make sure the draft strictly aligns with the input, no deviation, if any discrepancy, flag it.

> Question if this is a GA/beta feature/ Early access feature or if required any specific additional prerequisites

**What changed:** the skill now compares each sentence with the input, lists discrepancies and statements to confirm, and always asks about the release stage if the inputs do not give one. The validator rejects vague words and unsupported release stages.

**Effect on the page:** the release stage, the Enterprise plan, and the standard Hevo steps were flagged. Details that the input does not state were removed, such as an OAuth login step.

**Commits:** skill [`518de8e`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/518de8e47da61e9719791c49b58c2e11c9757e5a), new skill draft [`44f98b2`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/44f98b21e82da100d29ab536180431a2142e900d), page edits [`6fb8184`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/6fb8184b957c813ce2aa2503343588a0749301b1). **Details:** [skill review log](skill-review-log.md), Review 1.

## Iteration 2: Content quality

**The reviewer asked for** a professional tone, specific and actionable instructions, precise terms instead of "this" and "it", search keywords, working links, comprehensive FAQs, easy navigation without sales language, and complete sentences.

**What changed:** 13 FAQs, 12 tested links, a search title and description, and no vague pronouns or visible placeholders.

**Commits:** [`1f7670a`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/1f7670a511913ae9611a7d3d36a88191f128ab63), [`bbb01c1`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/bbb01c1523b598c34e222ffeba3d19667209abe4). **Details:** [content review log](content-review-log.md), with all eight comments and before and after examples.

## Iteration 3: Rejected change

**What went wrong:** to clear the placeholders, Claude Code moved eight unanswered questions out of the page. The publish check then passed.

**The reviewer's decision:**

> This deviates from the sanity check that blocks a publish

> Keep the open questions

**What changed:** the eight questions went back into the page, and four FAQ statements that need confirmation were flagged in the same way.

**Commit:** [`c55da93`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/c55da937b9c36dfbccecb5a580129bde7a821726). **Details:** [content review log](content-review-log.md), "Follow-up decision".

## Iteration 4: Stricter publish check

**The reviewer asked for:**

> Add stricter check and update

**What changed:** each question has an ID, a status, and a recorded answer. The publish check fails if a blocking question is open, if its comment is missing from the page, or if the inputs have gaps.

**Evidence:** the mistake from iteration 3 was repeated on purpose on a new skill draft. The old check passed it. The new check fails it with 8 errors.

**Commit:** [`18fcc5d`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/18fcc5dd8e4dac7a7b7f0074fe3aa8f1b3a5052c). **Details:** [skill review log](skill-review-log.md), Review 2.

## Iteration 5: Check against the brief

**The reviewer asked:**

> Does our process strictly aligns with whatever they want

**What the check found, and what changed:**

- The Parts 3 and 5 document only linked to the actual outputs. It now shows the output and the validator result for Inputs A, B, and C.
- Four FAQ statements went beyond the inputs. They were removed or replaced with what the ticket says. Their questions stay on record.

**Details:** [Parts 3 and 5](parts-3-and-5.md) and [content review log](content-review-log.md), "Final check against the assignment brief".

## Iteration 6: SEO keywords

**The reviewer asked for** a keywords section after the page description, "with all seo keywords to increase searchability".

**What changed:** the page metadata now has 25 keywords, such as "Orbitly CRM connector", "Orbitly CRM API key", and "Orbitly CRM data replication". Each keyword matches a topic that the page covers.

**Limit:** Google does not use keyword metadata for ranking. The list can help the search on a documentation site, if that search reads it. The page title, description, headings, and FAQs also contain the main search terms.

**Commit:** [`a4dd3a3`](https://github.com/shubhraPati-sudo/orbitly_docs/commit/a4dd3a3f7cc00377df619bdefe68a2cd9e86e14e). **Details:** [content review log](content-review-log.md), comment 4.

## Current status

- **Draft check:** passes.
- **Publish check:** fails, as intended. Engineering has not answered the eight blocking [open questions](open-questions.md).
- **Not checked:** the drafting rules are checked only in part by the script, and the eight content criteria are not part of the skill. Both rely on a human review.
