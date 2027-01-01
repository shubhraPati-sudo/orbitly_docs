I've drafted the Orbitly CRM Source page and its question list. The page is not ready to publish: 10 of the 11 open questions block it. There were no engineering notes or earlier configuration in `inputs/`, so every connector fact comes from `orbitly_crm.yaml`.

**Validator output**
```
GAP    The release stage is not stated. Ask whether the connector is GA, beta, or Early Access, and whether it needs additional prerequisites.
PASS (draft mode): 0 error(s), 1 input gap(s).
```
The script cannot judge whether a sentence is true, clear, or useful, so the page still needs your review.

## Questions for engineering

| ID | Question | Blocks publishing |
| --- | --- | --- |
| Q1 | Is the connector GA, in beta, or in Early Access? Does it need additional prerequisites? | Yes |
| Q2 | Where is an API key created, and who can create one? The "Creating an API Key" section is left out until this is answered. | Yes |
| Q3 | What are the exact screens, labels, and clicks for OAuth and for the API key? | Yes |
| Q4 | Does OAuth need a specific role or plan? Do the two scopes cover all four objects? | Yes |
| Q5 | Are the standard Hevo steps correct for this connector? | Yes |
| Q6 | Does the 60-minute default apply to all teams? What are the maximum frequency and custom range? | Yes |
| Q7 | Which historical sync durations are allowed, and can the value be changed after the Pipeline is created? | Yes |
| Q8 | Does the historical sync duration apply to the Full Load objects, `activities` and `users`? | Yes |
| Q9 | What is the name of the column that flags deleted rows, and what value does it have? | Yes |
| Q10 | What happens to rows whose records are deleted from `activities` and `users`? | Yes |
| Q11 | Who sets the 100 requests per minute limit, and is it per account, user, or key? | No |

## Discrepancies
- **Default frequency (Q6):** the configuration says 60 minutes. The skill's house-style file says Hevo's shared frequency page gives 6 hours for teams created after Release 2.21. I did not open the live page. The draft uses 60 minutes.
- **Within the configuration:** I found no conflicts.

## Statements to confirm
`questions.md` has the full list with reasons. In short:
- **Template text:** the introduction, the active-account prerequisite, Hevo roles, UI steps and labels, the Data Model lead-in, and the revision entry.
- **My reading of the settings:**
  - Enterprise is an Orbitly CRM plan, not a Hevo plan.
  - The OAuth scopes are what the user grants to Hevo.
  - The rate limit applies to API requests.
  - Full Load ingests all data in every run.
  - Incremental ingests new and updated records using `updated_at`.
  - Historical data follows the selected duration.
  - Deleted `contacts` and `deals` rows are kept and flagged.
  - Deleted `activities` and `users` records are not flagged.

You also need to set the Revision History date, which is currently `TBC`.

Files are in `drafts/orbitly_crm/`:
- orbitly-crm.md
- questions.md
