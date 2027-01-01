I've drafted the Orbitly CRM page, and it passes validation, but it isn't ready to publish. Engineering needs to answer 15 questions first, and 14 of them block publishing.

The script can't judge whether a sentence is true, clear, or useful, so the page still needs your review.

**Validator output** (after the 8 gaps, which are all covered in the questions):
```
PASS (draft mode): 0 error(s), 8 input gap(s).
```

## Questions for engineering
**Blocks publishing**
1. What are the correct default and minimum ingestion frequencies, and does the default apply to all teams?
2. Is API key authentication still supported? If so, does it need a specific plan, and who creates the key, and where?
3. Was the `activities` object removed intentionally?
4. Was the `users` object removed intentionally?
5. Which cursor field does `contacts` use? It was removed.
6. What is the primary key of `deals`? It was removed.
7. Was the OAuth scope `crm.schemas.read` removed intentionally, and is `crm.objects.read` enough?
8. Does Hevo capture deleted records? The `deletes` block was removed.
9. Does Hevo ingest historical data, and can the user set the duration? The `historical_sync` block was removed.
10. Is there a rate limit, and what happens when it is reached? The setting is commented out.
11. Is the connector GA, in beta, or in Early Access, and does it need additional prerequisites?
12. What are the screens and labels for each authentication method, and does authorizing Hevo need a specific Orbitly CRM role?
13. Are the standard Hevo steps correct for this connector?
14. Are there any limitations?

**Does not block publishing**

15. Is there a maximum frequency or a custom range?

## Discrepancies
- **Frequency:** the default (15 minutes) is lower than the minimum (30 minutes). The page shows `TBC` for both.
- **API key:** `auth.methods` lists `api_key`, but its settings block is gone. The page still offers both methods until question 2 is answered.
- **Shared Hevo default:** the configuration says 15 minutes. The house style says the shared Hevo page gives 6 hours for teams created after Release 2.21. I didn't check the live page.

## Statements to confirm
- **Standard template text:** this covers the introduction, the account prerequisite, Hevo roles, setup steps and labels, the Data Model lead-in, and "New document." The template also links Team Administrator and Pipeline Administrator to the same `#administrator` anchor, so check the second link.
- **My reading of the settings:** this covers the authentication wording in the introduction, Prerequisites, and step 5, and the two Incremental Data sentences.

## Before you publish
Replace the `TBC` date in Revision History. Once the questions are resolved, run:

```
python3 .claude/skills/draft-source-page/scripts/validate_draft.py --config inputs/orbitly_crm_revised.yaml --draft drafts/orbitly_crm/orbitly-crm.md --publish
```

If engineering changes the configuration, draft the page again from the corrected file.

Files are in drafts/orbitly_crm:
- orbitly-crm.md
- questions.md
