I've drafted the Orbitly CRM page, and it passes the validator in draft mode. It isn't ready to publish: 11 of the 12 questions for engineering block it. The revised configuration drops or changes a lot from the baseline without explanation, so check first that it's the right file and not a partial export.

**Final validator output**
```
GAP    auth.methods lists 'api_key', but there is no auth.api_key block.
GAP    objects.contacts is incremental but has no cursor_field.
GAP    objects.deals has no primary_key.
GAP    deletes is missing.
GAP    rate_limit is commented out.
GAP    historical_sync is missing.
GAP    sync.default_frequency_minutes (15) is lower than sync.min_frequency_minutes (30). Publish neither value until this is resolved.
PASS (draft mode): 0 error(s), 7 input gap(s).
```

**Questions that block publishing**
1. Is API key authentication still supported? It is listed as a method, but its settings were removed. The page covers OAuth only for now.
2. What are the correct ingestion frequencies? The default (15 minutes) is lower than the minimum (30), and the default was previously 60. Both cells are `TBC`.
3. Were the `activities` and `users` objects removed intentionally? The page doesn't mention them.
4. What happens to deleted records, and was the `deletes` block removed intentionally?
5. What is the primary key of `deals`? It was removed, so the cell is `TBC`.
6. What is the cursor field of `contacts`? It was removed, so the cell is `TBC`.
7. Does Hevo ingest historical data, and can users set the duration? These settings were removed.
8. What are the exact OAuth steps, button labels, and required role? Step 5 is too general to follow without them.
9. Is `crm.objects.read` the only scope needed, and does the user have to grant it? `crm.schemas.read` was removed.
10. Does a rate limit apply, and what does Hevo do when it is reached? The setting is commented out.
11. What are the known limitations? The inputs state none, so that section is empty.

**Question that doesn't block publishing**

12. Is there a maximum ingestion frequency or a custom range?

**Before you publish**
- **Review the text:** the script can't judge whether a sentence is true, clear, or useful.
- **Fill in the Revision History:** the date is `TBC`. Change "New document." if this updates an existing page.
- **Run the final check:** once the answers are in the configuration and the page, run the validator again with `--publish`. It fails while any `ENG-QUESTION` comment or `TBC` cell remains.

Files are in drafts/orbitly_crm:
- orbitly-crm.md
- questions.md
