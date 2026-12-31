I've drafted the Orbitly CRM Source page, and it passes validation in draft mode. It isn't ready to publish: the configuration has seven gaps, and the page still has open questions and `TBC` cells.

**Files**
- `drafts/orbitly_crm/orbitly-crm.md`: the page
- `drafts/orbitly_crm/questions.md`: the questions, with where each gap is in the input and how it affects the page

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

**Questions for engineering, most serious first**
1. What are the default and minimum ingestion frequencies? The configured default (15 minutes) is below the minimum (30 minutes), so both cells are `TBC`.
2. Is API key authentication supported? It is listed but has no settings, so the page describes OAuth only.
3. What is the primary key of `deals`?
4. Which cursor field does `contacts` use?
5. What happens in the Destination when a record is deleted in Orbitly CRM?
6. Does Hevo ingest historical data? If so, what is the default duration, and can users change it?
7. What is the API rate limit, and what does Hevo do when it is reached? The setting is commented out, so I treated it as absent.
8. What are the exact screens and button labels for OAuth authorization? Step 5 is generic until we have them.
9. Is a specific Orbitly CRM plan or user role needed to authorize Hevo?
10. What are the known limitations?
11. Is there a maximum frequency or a custom range, and do the values vary by team creation date?

**Check when you review**
- **Empty sections:** Source Considerations and Limitations contain only a question for engineering.
- **`contacts` wording:** the page says Hevo ingests new and updated `contacts` records because the configuration marks the object as incremental. Confirm this when question 4 is answered.
- **Revision date:** it is `TBC`, so add it when you publish.

This page is a draft. The script can't judge whether a sentence is true, clear, or useful, so it still needs your review. Once the questions are answered, update the page and run this before publishing:

```
python3 .claude/skills/draft-source-page/scripts/validate_draft.py --config inputs/orbitly_crm_revised.yaml --draft drafts/orbitly_crm/orbitly-crm.md --publish
```

If engineering answers in a notes file instead of the configuration, add `--notes <file>`.
