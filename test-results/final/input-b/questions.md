# Questions for engineering: Orbitly CRM

"Configuration" means `inputs/orbitly_crm_revised.yaml`. "Baseline" means the previous version, `inputs/orbitly_crm.yaml`. Baseline values appear here only to support the questions. None of them was copied to the page.

## Questions

1. **Is API key authentication still supported? If so, what does it require, where does the reader create the key, and what is the field label?** `auth.methods` lists `api_key`, but there is no `auth.api_key` block. The baseline had one, with `requires_plan: Enterprise` and `header: X-Orbitly-Key`. Was its removal intentional, and does the plan requirement still apply? The page names API key as a method because `auth.methods` lists it, but gives no requirement and no steps to create a key. **Blocks publishing: Yes**
2. **What are the default and minimum ingestion frequencies?** `sync.default_frequency_minutes` is 15, which is lower than `sync.min_frequency_minutes`, 30. The default changed from 60 in the baseline; the minimum did not change. Was the change intentional? Both table cells are `TBC`. **Blocks publishing: Yes**
3. **What is the cursor field of `contacts`?** `contacts` is `incremental`, but has no `cursor_field`. The baseline had `updated_at`. Was its removal intentional, and is the object still Incremental? The table cell is `TBC`. **Blocks publishing: Yes**
4. **What is the primary key of `deals`?** `deals` has no `primary_key`. The baseline had `id`. Was its removal intentional? The table cell is `TBC`. **Blocks publishing: Yes**
5. **Was the `activities` object removed intentionally?** The baseline had it, with primary key `id` and `full_load` replication. The configuration does not. The page does not mention it. If the removal is an error, the Data Model is incomplete. **Blocks publishing: Yes**
6. **Was the `users` object removed intentionally?** The baseline had it, with primary key `id` and `full_load` replication. The configuration does not. The page does not mention it. If the removal is an error, the Data Model is incomplete. **Blocks publishing: Yes**
7. **How does Hevo handle records that are deleted in Orbitly CRM?** `deletes` is missing. The baseline had `method: soft_delete_flag` for `contacts` and `deals`. Was its removal intentional? The page says nothing about deleted records. If deletes are supported, also give the name of the column that flags them. **Blocks publishing: Yes**
8. **Is there an API rate limit, and what does Hevo do when it is reached?** `rate_limit` is commented out, with `requests_per_minute: 100`. The baseline had the same value as an active setting, with `on_limit: backoff_and_retry`, which is not in the commented-out block. Was this intentional? Source Considerations is empty until this is answered. **Blocks publishing: Yes**
9. **Does Hevo ingest historical data, for what default duration, and can the reader change it?** `historical_sync` is missing. The baseline had `default_days: 365` and `configurable: true`. Was its removal intentional? The page has no **Historical Sync Duration** field and no Historical Data bullet. **Blocks publishing: Yes**
10. **Is `crm.objects.read` the only OAuth scope that Hevo needs?** The baseline `auth.oauth2.scopes` also had `crm.schemas.read`. Was its removal intentional? The page lists only `crm.objects.read`. **Blocks publishing: Yes**
11. **Is this connector GA, in beta, or in Early Access, and does it need any additional prerequisites?** The configuration gives neither. For example, does the person who authorizes Hevo need a specific role in Orbitly CRM? The page makes no statement about either. If the connector is not GA, the page needs a note. **Blocks publishing: Yes**
12. **Does the default ingestion frequency apply to all teams, and is there a maximum or a custom range?** The configuration has a single default. The shared Hevo page on ingestion frequency gives a default of 6 hours for teams created after Release 2.21, according to the house style guide. The answer decides whether the frequency table needs more rows or columns. **Blocks publishing: Yes**
13. **Are the standard Hevo steps correct for this connector, and what does the reader click to authenticate?** The steps come from the template. The configuration does not describe the authentication screen, so step 5 names no buttons. See "Statements to confirm". **Blocks publishing: Yes**
14. **What are the limitations of this connector?** The configuration states none, so the section is empty. **Blocks publishing: Yes**

## Status

| ID | Question | Blocks publishing | Status | Answer and source |
| --- | --- | --- | --- | --- |
| Q1 | Whether API key authentication is supported, and its requirements | Yes | Open | - |
| Q2 | Default and minimum ingestion frequencies | Yes | Open | - |
| Q3 | Cursor field of `contacts` | Yes | Open | - |
| Q4 | Primary key of `deals` | Yes | Open | - |
| Q5 | Whether `activities` was removed intentionally | Yes | Open | - |
| Q6 | Whether `users` was removed intentionally | Yes | Open | - |
| Q7 | Handling of deleted records | Yes | Open | - |
| Q8 | API rate limit, and behavior at the limit | Yes | Open | - |
| Q9 | Historical data, default duration, and whether it can be changed | Yes | Open | - |
| Q10 | Whether the list of OAuth scopes is complete | Yes | Open | - |
| Q11 | Release stage, and additional prerequisites | Yes | Open | - |
| Q12 | Whether the default frequency applies to all teams, and any maximum | Yes | Open | - |
| Q13 | Whether the standard Hevo steps are correct, and the authentication controls | Yes | Open | - |
| Q14 | Limitations of the connector | Yes | Open | - |

## Discrepancies

| Conflict | Version 1 | Version 2 | Question |
| --- | --- | --- | --- |
| API key is listed as a method, but is not defined | `methods: [oauth2, api_key]` | `auth` has an `oauth2` block, but no `api_key` block | Q1 |
| The default frequency is lower than the minimum | `default_frequency_minutes: 15` | `min_frequency_minutes: 30` | Q2 |
| `contacts` is incremental, but has no cursor field | `replication: incremental` | No `cursor_field` for `contacts` | Q3 |
| The default frequency differs from the shared Hevo page | `default_frequency_minutes: 15` | House style guide, on the shared page: "a default of 6 hours for teams created after Release 2.21" | Q12 |
| The standard Hevo page has a historical sync field | Template: "**Historical Sync Duration**" | No `historical_sync` in the configuration | Q9 |

The differences between the configuration and the baseline are in Q1 to Q10.

## Statements to confirm

| Statement on the page | Why it needs confirmation |
| --- | --- |
| "You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse." | Standard Hevo text from the template. |
| "You can authenticate your Orbitly CRM account with Hevo using OAuth or an API key." | Interpretation of `auth.methods`. The API key part depends on Q1. |
| "An active Orbitly CRM account from which data is to be ingested exists." | Standard Hevo text from the template. |
| The Hevo roles in Prerequisites | Standard Hevo text from the template. The Team Administrator and Pipeline Administrator links have the same target in the template. |
| The page names, buttons, and order of steps in "Configuring Orbitly CRM as a Source", such as **Test & Continue** | Standard Hevo text from the template. The configuration describes no Hevo screens. |
| "Authorize Hevo to access your Orbitly CRM account with the `crm.objects.read` scope." | Interpretation of `auth.oauth2.scopes`. |
| "Provide your Orbitly CRM API key." | Interpretation of `api_key` in `auth.methods`. Depends on Q1. |
| "Hevo ingests new and updated records for the `contacts` and `deals` objects." | Interpretation of `replication: incremental`. |
| "For the `deals` object, Hevo uses the `updated_at` field." | Interpretation of `cursor_field: updated_at`. |
| "The following is the list of tables (objects) that are created at the Destination when you run the Pipeline" | Standard Hevo text from the template. |
| "New document." in Revision History, with release `NA` | Standard text from the template. The baseline suggests that an earlier page could exist. If so, this entry must change. |
