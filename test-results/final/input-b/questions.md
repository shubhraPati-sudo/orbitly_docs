# Questions for engineering: Orbitly CRM

- Configuration: `inputs/orbitly_crm_revised.yaml`
- Baseline, used only to find changes: `inputs/orbitly_crm.yaml`
- Engineering notes: none provided

## Questions

1. **What are the correct default and minimum ingestion frequencies, and does the default apply to all teams?** `sync.default_frequency_minutes` is `15`, which is lower than `sync.min_frequency_minutes`, `30`. The default was `60` in the baseline; was that change intentional? Both table cells are `TBC`. **Blocks publishing: Yes**
2. **Is API key authentication still supported?** `auth.methods` lists `api_key`, but the `auth.api_key` block, with `header` and `requires_plan`, was removed. Was that intentional? The page currently offers both methods.
   - If it is supported: does it require a specific Orbitly CRM plan (the baseline had `requires_plan: Enterprise`), who can create a key, and where? The page has no steps for creating a key.
   - If it is not supported: the API key text must be removed from the introduction, Prerequisites, and step 5.

   **Blocks publishing: Yes**
3. **Was the `activities` object removed intentionally?** It is in the baseline but not in the configuration. The page does not mention it. If the removal is a mistake, the Data Model and Data Replication sections are incomplete. **Blocks publishing: Yes**
4. **Was the `users` object removed intentionally?** It is in the baseline but not in the configuration. The page does not mention it. If the removal is a mistake, the Data Model and Data Replication sections are incomplete. **Blocks publishing: Yes**
5. **Which cursor field does Hevo use for `contacts`?** `objects.contacts` has `replication: incremental`, but its `cursor_field` was removed. Was that intentional? The table cell is `TBC`, and the Incremental Data bullet names a field for `deals` only. **Blocks publishing: Yes**
6. **What is the primary key of `deals`?** `objects.deals.primary_key` was removed. Was that intentional? The table cell is `TBC`. **Blocks publishing: Yes**
7. **Was the OAuth scope `crm.schemas.read` removed intentionally?** `auth.oauth2.scopes` now has only `crm.objects.read`. Is that scope sufficient for every object on the page? Step 5 names only this scope. **Blocks publishing: Yes**
8. **Does Hevo capture deleted records for this connector?** The `deletes` block (`supported_objects` and `method`) was removed. Was that intentional? If deletes are captured, for which objects, and how do they appear in the Destination? If they are not captured, should the page list this under Limitations? The page says nothing about deleted records. **Blocks publishing: Yes**
9. **Does Hevo ingest historical data, and can the user set the duration?** The `historical_sync` block (`default_days` and `configurable`) was removed. Was that intentional? The page has no Historical Data bullet and no **Historical Sync Duration** field in step 6. **Blocks publishing: Yes**
10. **Does an API rate limit apply, and what does Hevo do when it is reached?** `rate_limit` is commented out (`requests_per_minute: 100`), and `on_limit` is no longer present even in the comment. Was that intentional? Source Considerations is empty. **Blocks publishing: Yes**
11. **Is this connector GA, in beta, or in Early Access, and does it need any additional prerequisites?** The configuration states neither. If the connector is not GA, the page needs a note, and Prerequisites may be incomplete. **Blocks publishing: Yes**
12. **What are the pages, buttons, and field labels for each authentication method?** `auth` describes no screens, so step 5 describes the actions without labels. Is authentication a separate step, or part of the **Configure your Orbitly CRM Source** page? Does a user need a specific Orbitly CRM role to authorize Hevo? **Blocks publishing: Yes**
13. **Are the standard Hevo steps correct for this connector?** They come from the template, not the configuration. See "Statements to confirm". **Blocks publishing: Yes**
14. **What are the limitations of this connector, if any?** The configuration states none. The Limitations section is empty. **Blocks publishing: Yes**
15. **Is there a maximum ingestion frequency or a custom range?** `sync` has only a default and a minimum. Live Hevo pages also list these values. The page omits them. **Blocks publishing: No**

## Discrepancies

| Conflict | Version 1 | Version 2 | Question |
| --- | --- | --- | --- |
| The default frequency is lower than the minimum | `default_frequency_minutes: 15` | `min_frequency_minutes: 30` | 1 |
| API key authentication is listed but not configured | `methods: [oauth2, api_key]` | `auth` contains only an `oauth2` block | 2 |
| The configured default differs from the shared Hevo default | `default_frequency_minutes: 15` | The skill's house style says that the shared Ingestion and Loading Frequency page "gives a default of 6 hours for teams created after Release 2.21". The live page was not checked for this draft. | 1 |

## Statements to confirm

| Statement on the page | Why it needs confirmation |
| --- | --- |
| The introduction: "You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse." | Standard Hevo text from the template. |
| "An active Orbitly CRM account from which data is to be ingested exists." | Standard Hevo text from the template. |
| The Hevo roles in Prerequisites | Standard Hevo text from the template. The template links both Team Administrator and Pipeline Administrator to the same `#administrator` anchor; confirm the second link. |
| The page names, buttons, and fields in "Configuring Orbitly CRM as a Source", such as **Test & Continue** and **Pipeline Name** | Standard Hevo text from the template. The configuration describes no Hevo screens. |
| "You can authenticate your Orbitly CRM account with Hevo using OAuth or an API key." | Interpretation of `auth.methods`. The API key part depends on question 2. |
| "An API key is available, if you want to authenticate using an API key." | Interpretation of `api_key` in `auth.methods`. Depends on question 2. |
| "Authorize Hevo to access your Orbitly CRM account with the `crm.objects.read` scope." | Interpretation of `auth.oauth2.scopes`. The configuration does not describe the authorization step. |
| "Provide the API key for your Orbitly CRM account." | Interpretation of `api_key` in `auth.methods`. The configuration does not describe this step. |
| "Hevo ingests data incrementally for the `contacts` and `deals` objects." | Interpretation of `replication: incremental`. |
| "For the `deals` object, Hevo ingests new and updated records using the `updated_at` field." | Interpretation of `replication: incremental` and `cursor_field: updated_at`. |
| "The following is the list of tables (objects) that are created at the Destination when you run the Pipeline" | Standard Hevo text from the template. |
| "New document." in Revision History | Standard Hevo text from the template. The writer must replace the `TBC` date with the publishing date. |
