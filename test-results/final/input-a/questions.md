# Questions for engineering: Orbitly CRM

Input: `inputs/orbitly_crm.yaml`. No engineering notes or baseline configuration were available.

## Questions

1. **Is this connector GA, in beta, or in Early Access, and does it need any additional prerequisites?** The configuration gives no release stage. The page makes no statement about it. If the connector is not GA, the page needs a note, and Prerequisites may be incomplete. **Blocks publishing: Yes**
2. **Where in Orbitly CRM does a user create an API key, and who can create one?** `auth.methods` includes `api_key`, but the configuration gives no navigation path, required role, or show-once warning. The "Creating an API Key" section is left out until this is answered. **Blocks publishing: Yes**
3. **What does the reader see and click to authenticate with each method?** `auth.methods` lists `oauth2` and `api_key`, but the configuration names no page, field, or button. Step 5 describes the two methods without UI labels. **Blocks publishing: Yes**
4. **Which Orbitly CRM role or plan, if any, does a user need to authorize Hevo through OAuth?** `auth.oauth2` gives only the scopes `crm.objects.read` and `crm.schemas.read`. `requires_plan: Enterprise` is set only under `auth.api_key`. Prerequisites states no OAuth requirement. Please also confirm that the two scopes cover all four objects. **Blocks publishing: Yes**
5. **Are the standard Hevo steps correct for this connector?** The page names, buttons, and the **Historical Sync Duration** label come from the template, not from the configuration. See "Statements to confirm". **Blocks publishing: Yes**
6. **Does the 60-minute default ingestion frequency apply to all teams, and what are the maximum frequency and the custom range?** `sync.default_frequency_minutes` is `60`, which differs from the shared Hevo page (see "Discrepancies"). `sync` has no maximum or custom range. The page shows only the configured default and minimum. **Blocks publishing: Yes**
7. **Which historical sync durations can the reader set, and can the value be changed after the Pipeline is created?** `historical_sync.configurable` is `true`, but it gives no allowed values and does not say when the value can be changed. The answer decides whether step 6 needs a list of values or a warning. **Blocks publishing: Yes**
8. **Does the historical sync duration apply to `activities` and `users`?** `historical_sync.default_days` is `365` for the whole connector, but these two objects use `replication: full_load`. The page says that Hevo ingests all their data in every run, so it is wrong if the 365-day duration limits them. **Blocks publishing: Yes**
9. **What is the name of the column that flags deleted rows, and what value does it have for a deleted row?** `deletes.method` is `soft_delete_flag`, but no column is named. Without it, readers cannot filter deleted rows. **Blocks publishing: Yes**
10. **What happens in the Destination to a row whose record is deleted from `activities` or `users`?** `deletes.supported_objects` lists only `contacts` and `deals`. Limitations says that Hevo does not flag deleted records for the other two objects, but the configuration does not say whether the rows are kept or removed. **Blocks publishing: Yes**
11. **Does Orbitly CRM or Hevo set the rate limit, and does it apply per account, per user, or per API key?** `rate_limit.requests_per_minute` is `100`, with no scope. The page gives the limit without saying who sets it or what it applies to. **Blocks publishing: No**

## Status

| ID | Question | Blocks publishing | Status | Answer and source |
| --- | --- | --- | --- | --- |
| Q1 | Release stage, and additional prerequisites | Yes | Open | - |
| Q2 | Where to create an API key, and who can create one | Yes | Open | - |
| Q3 | UI steps and labels for each authentication method | Yes | Open | - |
| Q4 | Role or plan required for OAuth, and scope coverage | Yes | Open | - |
| Q5 | Whether the standard Hevo steps are correct | Yes | Open | - |
| Q6 | Whether the default frequency applies to all teams; maximum and custom range | Yes | Open | - |
| Q7 | Allowed historical sync durations, and whether the value can be changed later | Yes | Open | - |
| Q8 | Whether the historical sync duration applies to Full Load objects | Yes | Open | - |
| Q9 | Name and value of the column that flags deleted rows | Yes | Open | - |
| Q10 | What happens to rows deleted from `activities` and `users` | Yes | Open | - |
| Q11 | Who sets the rate limit, and what it applies to | No | Open | - |

## Discrepancies

| Topic | Configuration | Standard Hevo text | Question |
| --- | --- | --- | --- |
| Default ingestion frequency | `default_frequency_minutes: 60` | The shared Ingestion and Loading Frequency page "gives a default of 6 hours for teams created after Release 2.21" (as recorded in `references/house-style.md`; the live page was not opened for this draft) | Q6 |

No conflicts were found within the configuration.

## Statements to confirm

| Statement on the page | Why it needs confirmation |
| --- | --- |
| "You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse." | Standard Hevo text from the template. |
| "An active Orbitly CRM account from which data is to be ingested exists." | Standard Hevo text from the template. |
| The Hevo roles in Prerequisites | Standard Hevo text from the template. |
| The page names, buttons, and field labels in "Configuring Orbitly CRM as a Source", such as **Test & Continue** and **Historical Sync Duration** | Standard Hevo text from the template. The configuration describes no Hevo screens (Q5). |
| "your Orbitly CRM account is on the Enterprise plan" | Interpretation of `auth.api_key.requires_plan: Enterprise` as an Orbitly CRM plan, not a Hevo plan. |
| "Authorize Hevo to access your Orbitly CRM account with the `crm.objects.read` and `crm.schemas.read` scopes." | Interpretation of `auth.oauth2.scopes` as the scopes that the user grants to Hevo. |
| "Hevo ingests historical data for the selected historical sync duration." | Interpretation of `historical_sync.default_days` and `configurable: true` (Q8). |
| "Hevo ingests new and updated records for the `contacts` and `deals` objects, using the `updated_at` field." | Interpretation of `replication: incremental` and `cursor_field: updated_at`. |
| "Hevo ingests all the data in the `activities` and `users` objects in every run of the Pipeline." | Interpretation of `replication: full_load` (Q8). |
| "Hevo retains the row in the Destination and flags it as deleted." | Based on `method: soft_delete_flag` and the comment "Deleted rows stay in the Destination and are flagged as deleted." |
| "The following is the list of tables (objects) that are created at the Destination when you run the Pipeline" | Standard Hevo text from the template. |
| "The API rate limit is 100 requests per minute." | Interpretation of `rate_limit` as a limit on API requests (Q11). |
| "Hevo does not flag deleted records for the `activities` and `users` objects." | Interpretation: these objects are not in `deletes.supported_objects` (Q10). |
| "New document." with release `NA` | Standard Hevo text from the template. The writer sets the date, which is `TBC`. |
