I've drafted the Orbitly CRM Source page, but it isn't ready to publish: six of the nine questions for engineering block it. The script can't judge whether a sentence is true, clear, or useful, so the page also needs your review.

**Validator output**
```
GAP    The release stage is not stated. Ask whether the connector is GA, beta, or Early Access, and whether it needs additional prerequisites.
PASS (draft mode): 0 error(s), 1 input gap(s).
```
I found no earlier configuration of this connector, so I couldn't check for removed or changed settings.

## Questions for engineering

**Blocks publishing**
- **Q1:** Is the connector GA, in beta, or in Early Access? Does it need additional prerequisites, such as an Orbitly plan for OAuth?
- **Q2:** What is the final name of the column that flags deleted rows? The notes say it is still being finalized.
- **Q3:** What pages, buttons, and field labels does the reader see for OAuth and for the API key? Must they approve the OAuth scopes?
- **Q4:** Does the 60-minute default ingestion frequency apply to all teams? What are the maximum frequency and any custom range?
- **Q5:** What historical sync durations can a reader select? Can the duration be changed later, and does it apply to `activities` and `users`, which use Full Load?
- **Q6:** Are the standard Hevo steps from the template correct for this connector?

**Does not block publishing**
- **Q7:** Who sets the limit of 100 requests per minute, and is it per account, user, or API key?
- **Q8:** What are the button and field labels for creating an API key in Orbitly?
- **Q9:** Why does `users` use Full Load? The notes explain only `activities`.

## Discrepancies
The configuration and the notes don't conflict with each other. There is one conflict with standard Hevo text:
- **Configuration:** the default ingestion frequency is 60 minutes.
- **Shared Hevo frequency page, as described in the house style:** the default is 6 hours for teams created after Release 2.21.

The draft uses 60 minutes until Q4 is answered.

## Statements to confirm
`questions.md` has the full list with reasons.
- **Standard template text:** the introduction, the active account prerequisite, the Hevo roles, all the Hevo steps and labels, the Data Model introduction, and the login and "save it in a secure location" wording for the API key.
- **My interpretation of settings:**
  - Enterprise is the reader's Orbitly plan, not a Hevo plan.
  - Hevo uses the two listed scopes for OAuth.
  - Historical data covers the duration the reader specifies.
  - Incremental objects ingest new and updated records using `updated_at`.
  - Full Load objects are ingested in full in every run.
  - Deleted records are not flagged for `activities` and `users`.

The Revision History date is `TBC`; please fill it in when you publish.

Files are in /tmp/claude-0/s/578331478573/scratchpad/runs/v4/AE/drafts/orbitly_crm:
- orbitly-crm.md
- questions.md
