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
| 2 | "Ensure that all instructions and explanations are specific, actionable, and free of ambiguity or unresolved placeholders." | Removed eight hidden question comments and the `TBC` date. The questions are now tracked in [open questions](open-questions.md). Prerequisites start with an instruction. Step 8 now says what to do, instead of "Proceed to configuring ...". The Data Model explains what a hyphen means. |
| 3 | "Replace vague references such as *this*, *that*, and *it* with precise terminology to maintain contextual clarity." | Replaced every "this" and "it" that stood in for a noun. For example, "When this limit is reached" is now "When the rate limit is reached". "That" remains only where it joins a clause, as in "the duration that you specify". |
| 4 | "Optimise content for search engine discoverability through the natural inclusion of relevant keywords." | Added a page title and description as metadata. Used the terms that readers search for, such as "Orbitly CRM API key", "historical data", and "API rate limit", in FAQ headings and text. |
| 5 | "Ensure that all internal links and external backlinks are relevant, accurate, functional, and appropriately placed." | Added links to eight more Hevo pages or sections, and links between sections of the page. Every link and anchor was opened and works. There are no external links: see "Decisions". |
| 6 | "Include comprehensive FAQs covering relevant user queries, use cases, common challenges, and troubleshooting scenarios based on the source material." | Added 13 FAQs in three groups: Setup and Authentication, Data Replication and Sync Frequency, and Troubleshooting. |
| 7 | "Prioritise clarity, usability, and ease of navigation without adopting promotional or overly sales-oriented language." | Added an overview of the page, a link to the FAQs, and links that let OAuth users skip the API key steps. Added no product claims. |
| 8 | "Use complete, grammatically correct sentences throughout and avoid sentence fragments." | Turned fragments into sentences. For example, "Default duration: 365 days." is now "The default duration is 365 days." Headings, table cells, and lead-in labels are not full sentences, as on other Hevo pages. |

## Measured result

| Measure | Before | After |
| --- | --- | --- |
| Unresolved placeholders in the page | 9 | 0 |
| "This" or "it" used in place of a noun | 3 | 0 |
| FAQs | 0 | 13 |
| Different Hevo pages or sections linked | 4 | 12 |
| Broken links or anchors | 0 | 0 |
| Publish check | Fail | Pass |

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
- **Open questions moved, not closed.** Removing the comments makes the page clean to read, but engineering has not answered the questions. As a result, the publish check no longer stops the page from being merged. The pull request and the [open questions](open-questions.md) file now carry that warning.
- **A guess was removed.** A draft FAQ answer said that users do not need to restart the Pipeline at the rate limit. No input supports it.
- **One FAQ uses Hevo's shared documentation.** The answer about reauthorizing OAuth is not in the Orbitly CRM inputs. It and three interpretations are listed for confirmation in the open questions file.
- **Style differs slightly from live Hevo pages.** Live Source pages that were read have no FAQs, and they use some of the phrases that this review replaced.
