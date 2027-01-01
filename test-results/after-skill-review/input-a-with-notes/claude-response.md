I've drafted the Orbitly CRM Source page and the list of questions for engineering. The page passes draft validation but isn't ready to publish, because 8 of the 11 questions block it.

The script can't judge whether a sentence is true, clear, or useful, so the page still needs your review. Final validator output:

```
GAP    The release stage is not stated. Ask whether the connector is GA, beta, or Early Access, and whether it needs additional prerequisites.
PASS (draft mode): 0 error(s), 1 input gap(s).
```

## Questions that block publishing
1. Is the connector GA, in beta, or in Early Access, and does it need additional prerequisites?
2. Does the 60-minute default ingestion frequency apply to all teams? What are the maximum frequency and the custom range?
3. What is the final name of the column that flags deleted rows? The notes say it is still being finalized.
4. What are the page names, field labels, and buttons for OAuth and API key authentication?
5. Is "Enterprise" an Orbitly plan, and does OAuth have a plan requirement?
6. Does the 365-day historical sync duration also apply to the Full Load objects, `activities` and `users`?
7. Which historical sync durations can users select, and can they change the value after creating the Pipeline?
8. Are the standard Hevo steps correct for this connector?

## Questions that don't block publishing
- Do the two OAuth scopes cover all four objects?
- Does the rate limit apply to an account, an API key, or a Pipeline?
- Why does `users` use Full Load?

## Discrepancies
The configuration and notes don't contradict each other. One value conflicts with standard Hevo text: the configuration sets a default frequency of 60 minutes, but the shared frequency page gives 6 hours for teams created after Release 2.21. I took the 6-hour figure from the skill's house style, not the live page. The draft uses 60 minutes.

## Statements to confirm
`questions.md` has the full list with reasons. Check these first:
- **Template text:** this covers the Hevo steps, UI labels, and roles. The Team Administrator and Pipeline Administrator links both go to the same `#administrator` anchor.
- **My interpretations:**
  - The Enterprise plan belongs to the Orbitly account.
  - The rate limit counts API requests.
  - Deleted records aren't flagged for `activities` and `users`.
- **Product name:** the configuration says "Orbitly CRM" and the notes say "Orbitly". I treated them as the same product.

## Before you publish
- Replace the `TBC` date in Revision History with the publication date.
- Resolve and remove each `ENG-QUESTION` comment, then run:

```
python3 .claude/skills/draft-source-page/scripts/validate_draft.py --config inputs/orbitly_crm.yaml --notes inputs/orbitly_ticket_notes.md --draft drafts/orbitly_crm/orbitly-crm.md --publish
```

I had no earlier configuration to compare against. If one exists, send it to me and I can check for removed or changed settings.

Files are in drafts/orbitly_crm:
- orbitly-crm.md
- questions.md
