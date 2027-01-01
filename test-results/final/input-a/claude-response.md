I've drafted the Orbitly CRM Source page and a list of questions for engineering. The draft passes validation but isn't ready to publish: 10 of the 12 questions are blocking. It's based on the configuration alone, as there were no engineering notes or earlier configuration to compare with.

```
GAP    The release stage is not stated. Ask whether the connector is GA, beta, or Early Access, and whether it needs additional prerequisites.
PASS (draft mode): 0 error(s), 1 input gap(s).
```

The script can't judge whether a sentence is true, clear, or useful, so the page still needs a human review.

## Questions that block publishing
1. Is the connector GA, in beta, or in Early Access, and does it need any additional prerequisites?
2. Does the 60-minute default ingestion frequency apply to all teams?
3. Is "Enterprise", which API key authentication requires, an Orbitly CRM plan or a Hevo plan?
4. Where does a user create or find the API key, and who can do this?
5. What are the OAuth screens and buttons, and what role or permission does the authorizing user need?
6. How does a user select API key authentication, where is the key entered, and what is the field called?
7. Are the standard Hevo steps correct for this connector?
8. Does the historical sync duration apply to `activities` and `users`, which are Full Load objects?
9. Which historical sync durations can a user select, and can the value be changed after the Pipeline is created?
10. Which column flags deleted rows, and what value does it contain?

## Questions that don't block publishing
11. Does the limit of 100 requests per minute apply to an account, an API key, or a Pipeline?
12. What happens in the Destination when an `activities` or `users` record is deleted?

## Discrepancy
The configuration sets a default frequency of 60 minutes. The style guide says Hevo's shared frequency page gives 6 hours for teams created after Release 2.21. The draft uses 60 minutes, and question 2 covers this.

## Statements to confirm
`questions.md` lists all 13, with reasons. They fall into two groups:
- **Standard Hevo text:** the introduction, the active account prerequisite, Hevo roles, setup steps and labels, and the data model introduction.
- **My reading of the settings:**
  - **Authentication:** the API key prerequisite and the OAuth authorization wording.
  - **Syncing:** how historical, Incremental, and Full Load data is ingested.
  - **Limits:** that the rate limit is on the API, and that deleted `activities` and `users` records aren't flagged.

## Before publishing
Resolve the open questions in the page and replace the `TBC` date in Revision History. Then run this from the project root:

```
python3 .claude/skills/draft-source-page/scripts/validate_draft.py --config inputs/orbitly_crm.yaml --draft drafts/orbitly_crm/orbitly-crm.md --publish
```

Files are in drafts/orbitly_crm:
- orbitly-crm.md
- questions.md
