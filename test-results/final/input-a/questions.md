# Questions for engineering: Orbitly CRM

Input: `inputs/orbitly_crm.yaml`. No engineering notes or baseline were available.

## Questions

1. **Is this connector GA, in beta, or in Early Access, and does it need any additional prerequisites?** The configuration does not give a release stage. The page makes no statement about it. If the connector is not GA, the page needs a note, and Prerequisites could be incomplete. **Blocks publishing: Yes**
2. **Does the default ingestion frequency of 60 minutes apply to all teams?** `sync.default_frequency_minutes` is `60`, which differs from the shared Hevo page (see "Discrepancies"). If it does not apply to all teams, the frequency table is wrong for some readers. **Blocks publishing: Yes**
3. **Is Enterprise an Orbitly CRM plan or a Hevo plan?** `auth.api_key.requires_plan` is `Enterprise`, but it does not say whose plan. The prerequisite says only that the Enterprise plan is required, so readers cannot tell which account to check. **Blocks publishing: Yes**
4. **Where in Orbitly CRM does a user create or find the API key, and who can do this?** `auth.api_key` gives only the header and the plan. The page has no "Creating an API Key" section until this is answered. **Blocks publishing: Yes**
5. **What are the OAuth screens and buttons, and which Orbitly CRM role or permission does the authorizing user need?** `auth.oauth2` gives only the scopes. Step 5 tells readers to authorize Hevo, but not how. **Blocks publishing: Yes**
6. **How does the user select API key authentication, on which page is the key entered, and what is the field label?** The configuration does not describe the screens. Step 5 describes the value instead of naming the field. **Blocks publishing: Yes**
7. **Are the standard Hevo steps correct for this connector?** They come from the template, not the configuration. See "Statements to confirm". **Blocks publishing: Yes**
8. **Does the historical sync duration apply to the Full Load objects, `activities` and `users`?** `historical_sync.default_days` is `365` with no object list, while `activities` and `users` have `replication: full_load`. The page says that Hevo ingests all the data in these objects, which is wrong if the duration limits them. **Blocks publishing: Yes**
9. **Which historical sync durations can the user select, and can the value be changed after the Pipeline is created?** `historical_sync.configurable` is `true`, but it gives no range and does not say when. The answer decides whether step 6 needs a list of values or a warning. **Blocks publishing: Yes**
10. **What is the name of the column that flags deleted rows, and what value does it contain?** `deletes.method` is `soft_delete_flag`, but no column is named. Without it, readers cannot filter deleted rows. **Blocks publishing: Yes**
11. **What does the rate limit of 100 requests per minute apply to: an account, an API key, or a Pipeline?** `rate_limit.requests_per_minute` does not give the scope. The page states the limit without a scope. **Blocks publishing: No**
12. **What happens in the Destination when a record is deleted from `activities` or `users`?** They are not in `deletes.supported_objects`. The page says only that Hevo does not flag these records. **Blocks publishing: No**

For the writer: the Revision History date is `TBC`. Replace it with the publication date, because `--publish` rejects `TBC`.

## Discrepancies

| Topic | Configuration | Standard Hevo text |
| --- | --- | --- |
| Default ingestion frequency (question 2) | `default_frequency_minutes: 60` | The shared Ingestion and Loading Frequency page, as summarized in `references/house-style.md`: "a default of 6 hours for teams created after Release 2.21" |

No conflicts were found within the configuration itself. The page uses the configured value.

## Statements to confirm

| Statement on the page | Why it needs confirmation |
| --- | --- |
| "You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse." | Standard Hevo text from the template. |
| "An active Orbitly CRM account from which data is to be ingested exists." | Standard Hevo text from the template. |
| The Hevo roles in Prerequisites | Standard Hevo text from the template. |
| The steps, page names, field names, and buttons in "Configuring Orbitly CRM as a Source", such as **Test & Continue** | Standard Hevo text from the template. The configuration describes no Hevo screens. |
| "If you want to authenticate using an API key, the key is available." | Interpretation: `api_key` is listed in `auth.methods`. |
| "Authorize Hevo to access your Orbitly CRM account." | Interpretation of `oauth2` in `auth.methods`. |
| "The duration for which you want to ingest existing data from the Source." | Interpretation of `historical_sync` with `configurable: true`. |
| "Hevo ingests historical data for the configured historical sync duration." | Interpretation of `historical_sync`. |
| "Hevo ingests new and updated records for the `contacts` and `deals` objects, using the `updated_at` field." | Interpretation of `replication: incremental` and `cursor_field`. |
| "Hevo ingests all the data in the `activities` and `users` objects in every run of the Pipeline." | Interpretation of `replication: full_load`. |
| "The following is the list of tables (objects) that are created at the Destination when you run the Pipeline" | Standard Hevo text from the template. |
| "The API rate limit is 100 requests per minute." | Interpretation: `rate_limit` does not say that the limit is on the API. |
| "Hevo does not flag deleted records for the `activities` and `users` objects." | Interpretation: these objects are not in `deletes.supported_objects`. |
