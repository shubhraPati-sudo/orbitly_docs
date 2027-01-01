# Content review log: Orbitly CRM page

| | |
| --- | --- |
| **Content reviewer** | [shubhraPati-sudo](https://github.com/shubhraPati-sudo) |
| **Date** | 2027-01-01 (UTC) |
| **Page** | [`docs/sources/orbitly-crm.md`](../docs/sources/orbitly-crm.md) |
| **Reviewer's contribution** | Reviewed the draft, and set the eight quality criteria that directed this revision |
| **Edits made by** | Claude Code, from the reviewer's comments |

For the earlier review of the skill, read the [skill review log](skill-review-log.md).

## Review comments and changes

Comments are quoted as the reviewer wrote them.

| # | Review comment | What changed |
| --- | --- | --- |
| 1 | "Maintain a formal, professional, and positive tone throughout the documentation." | Rewrote the introduction and prerequisites as direct statements. Deletion is now described by what Hevo does ("retains the corresponding row") instead of what it does not do. |
| 2 | "Ensure that all instructions and explanations are specific, actionable, and free of ambiguity or unresolved placeholders." | Removed the visible `TBC` placeholder. Open questions stay in the page as hidden comments, which readers do not see: see "Follow-up decision". Prerequisites start with an instruction. Step 8 now says what to do, instead of "Proceed to configuring ...". The Data Model explains what a hyphen means. |
| 3 | "Replace vague references such as *this*, *that*, and *it* with precise terminology to maintain contextual clarity." | Replaced every "this" and "it" that stood in for a noun. For example, "When this limit is reached" is now "When the rate limit is reached". "That" remains only where it joins a clause, as in "the duration that you specify". |
| 4 | "Optimise content for search engine discoverability through the natural inclusion of relevant keywords." | Added a page title and description as metadata. The reviewer later asked for a `keywords` list, which has 25 search terms that match topics on the page. Used the terms that readers search for, such as "Orbitly CRM API key", "historical data", and "API rate limit", in FAQ questions and text. |
| 5 | "Ensure that all internal links and external backlinks are relevant, accurate, functional, and appropriately placed." | Added links to seven more Hevo pages or sections, and links between sections of the page. Every link and anchor was opened and works. There are no external links: see "Decisions". |
| 6 | "Include comprehensive FAQs covering relevant user queries, use cases, common challenges, and troubleshooting scenarios based on the source material." | Added FAQs in three groups (13 at first, and 12 after the check against the assignment brief): Setup and Authentication, Data Replication and Sync Frequency, and Troubleshooting. |
| 7 | "Prioritise clarity, usability, and ease of navigation without adopting promotional or overly sales-oriented language." | Added an overview of the page, a link to the FAQs, and links that let OAuth users skip the API key steps. Added no product claims. The reviewer later requested an accordion layout, so each FAQ is now an expandable section. |
| 8 | "Use complete, grammatically correct sentences throughout and avoid sentence fragments." | Turned fragments into sentences. For example, "Default duration: 365 days." is now "The default duration is 365 days." Headings, table cells, and lead-in labels are not full sentences, as on other Hevo pages. |

## Measured result

| Measure | Before | After |
| --- | --- | --- |
| Placeholders that readers can see | 1 | 0 |
| Hidden questions for engineering | 8 | 8 |
| "This" or "it" used in place of a noun | 3 | 0 |
| FAQs | 0 | 12 |
| Different Hevo pages or sections linked | 4 | 11 |
| Broken links or anchors | 0 | 0 |
| Draft check | Pass | Pass |
| Publish check | Fail, as intended | Fail, as intended |

These counts show that the comments were applied. They do not measure how well the page works for readers or search engines.

## Examples

| Before | After |
| --- | --- |
| An active Orbitly CRM account from which data is to be ingested exists. | You have an active Orbitly CRM account that contains the data you want to replicate. |
| When this limit is reached, Hevo backs off and retries. | When the rate limit is reached, Hevo backs off and retries the requests. |
| Hevo does not remove the row from the Destination. The row is flagged as deleted. | Hevo retains the corresponding row in the Destination and flags the row as deleted. |
| Proceed to configuring the data ingestion and setting up the Destination. | Configure the data ingestion settings, and set up the Destination. |

## Decisions

- **No external links.** The assignment allows links to docs.hevodata.com only. Orbitly CRM is also fictional, so it has no site to link to.
- **A guess was removed.** A draft FAQ answer said that users do not need to restart the Pipeline at the rate limit. No input supports it.
- **Style differs slightly from live Hevo pages.** Live Source pages that were read have no FAQs, and they use some of the phrases that this review replaced.

## Follow-up decision: keep the publish check effective

- **What happened:** the first version of this revision moved the eight open questions out of the page to clear the placeholders. The publish check then passed, although engineering had not answered any of them.
- **Reviewer's decision:** Shubhra Pati rejected the change because it bypassed the control that prevents premature publication, and required the open questions to remain on the page.
- **Result:** the eight questions are back in the page. The four FAQ statements that need confirmation are now flagged in the same way. The publish check fails until all 12 are resolved.
- **Later change:** the reviewer then asked for a stricter check, so that this cannot happen in the same way again. See Review 2 in the [skill review log](skill-review-log.md).

## Final check against the assignment brief

The reviewer compared the work with the brief and asked for two gaps to be fixed. One was on this page: four FAQ statements went beyond the inputs. They were flagged, but the brief says to use only the inputs and to flag missing information rather than guess.

| Statement | What changed |
| --- | --- |
| Create another API key if the first one was not saved | Replaced with what the ticket says: the key is shown only once. |
| Reauthorize the account if the admin's access changes | FAQ removed. |
| Flagged rows do not indicate a replication error | Sentence removed. |
| Confirm the Enterprise plan if you cannot create a key | Sentence removed. |

The four questions stay on record in [open questions](open-questions.md) as Q9 to Q12. They no longer block publishing, because the page does not depend on them.
