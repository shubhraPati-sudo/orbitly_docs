I've drafted the Orbitly CRM Source page. It passes the draft check but isn't ready to publish, because six questions for engineering are still open.

**Validator output:** `PASS (draft mode): 0 error(s), 0 input gap(s).`

The input check also found no gaps. I found no earlier Orbitly configuration in `inputs/`, so I couldn't check for removed or changed settings.

## Questions that block publishing
Each has an `ENG-QUESTION` comment in the page.
1. What is the final name of the column that flags deleted rows, and what value does it hold? The notes say the name is still being finalized, so the page doesn't name it.
2. What are the screens and button labels in the OAuth flow, and where does the user choose between OAuth and an API key?
3. What is the API key field called, and which page is it on?
4. Does the historical sync duration also limit the Full Load objects, `activities` and `users`?
5. Does the 60-minute default frequency apply to all teams? Hevo's shared frequency page gives 6 hours for teams created after Release 2.21.
6. Which historical sync durations can the user select, and can the value be changed after the Pipeline is created?

## Questions that don't block publishing
7. Are there a maximum frequency and a custom frequency range?
8. What happens in the Destination when a record is deleted from `activities` or `users`?
9. Why does `users` use Full Load? The notes explain only `activities`.

## Before you publish
- **Revision date:** replace the `TBC` in Revision History with the publication date.
- **Review:** this is a draft. The script compares values and names, but it can't judge whether a sentence is true, clear, or useful. Check step 5 (authentication) most closely, because the inputs don't describe those screens.
- **Final check:** once the answers are in and the comments are removed, run:

```
python3 .claude/skills/draft-source-page/scripts/validate_draft.py --config inputs/orbitly_crm.yaml --notes inputs/orbitly_ticket_notes.md --draft drafts/orbitly_crm/orbitly-crm.md --publish
```

Files are in `drafts/orbitly_crm/`:
- `orbitly-crm.md`
- `questions.md`
