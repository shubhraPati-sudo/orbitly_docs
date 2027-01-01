# Questions for engineering: Orbitly CRM

Input: `inputs/orbitly_crm_revised.yaml`. No engineering notes were provided.

1. **What are the default and minimum ingestion frequencies?** `sync.default_frequency_minutes` is 15, but `sync.min_frequency_minutes` is 30, so the default is below the minimum. Both cells in the frequency table are `TBC`.
2. **Is API key authentication supported?** `auth.methods` lists `api_key`, but there is no `auth.api_key` block. The page describes OAuth only. If API keys are supported, we also need the steps to create a key, who can create one, and any plan requirement.
3. **What is the primary key of `deals`?** `objects.deals` has no `primary_key`. The Data Model cell is `TBC`.
4. **Which cursor field does `contacts` use?** `objects.contacts` is `incremental` but has no `cursor_field`. The Data Model cell is `TBC`, and Incremental Data names a field for `deals` only. If `contacts` is not incremental, its mode and the Incremental Data text must also change.
5. **What happens in the Destination when a record is deleted in Orbitly CRM?** `deletes` is missing. The page says nothing about deleted records, and it does not claim that deletes are unsupported.
6. **Does Hevo ingest historical data? If so, what is the default duration, and can users change it?** `historical_sync` is missing. The page has no Historical Data bullet and no Historical Sync Duration field.
7. **What is the API rate limit, and what does Hevo do when it is reached?** `rate_limit` is commented out (`requests_per_minute: 100`), so the draft treats it as absent. Source Considerations is empty until this is answered.
8. **What are the exact screens and button labels for OAuth authorization?** The input has only the OAuth scope. Step 5 of the configuration procedure is generic and is not yet enough for a reader to follow.
9. **Is a specific Orbitly CRM plan or user role needed to authorize Hevo?** The input states neither. Prerequisites may be incomplete.
10. **What are the known limitations?** The input states none. Limitations is empty until this is answered.
11. **Is there a maximum ingestion frequency or a custom range, and do the values vary by team creation date?** Live pages list these, but `sync` does not. The frequency table omits them.
