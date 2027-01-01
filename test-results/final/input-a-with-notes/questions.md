# Questions for engineering: Orbitly CRM

## Questions

1. **Is this connector GA, in beta, or in Early Access, and does it need any additional prerequisites?** Neither input gives a release stage. Also confirm whether OAuth needs a specific Orbitly plan: the configuration gives a plan only for the API key (`auth.api_key.requires_plan: Enterprise`). If the connector is not GA, the page needs a note, and Prerequisites may be incomplete. **Blocks publishing: Yes**
2. **What is the final name of the column that flags deleted rows?** The notes say that the name "is still being finalized", and `deletes.method` is `soft_delete_flag` with no column named. Without the name, readers cannot filter deleted rows. **Blocks publishing: Yes**
3. **What does the reader see when authenticating with each method?** The inputs list `oauth2` and `api_key`, but describe no Hevo screens. Give the page names, buttons, and field labels, and confirm whether the reader must approve the scopes in `auth.oauth2.scopes`. Step 5 of the configuration section only describes the actions until this is answered. **Blocks publishing: Yes**
4. **Does the default ingestion frequency of 60 minutes apply to all teams?** `sync.default_frequency_minutes` is `60`, but the shared Hevo page gives 6 hours for teams created after Release 2.21. See "Discrepancies". Also give the maximum frequency and any custom range, which other Source pages list and the configuration does not. The frequency table could be wrong for newer teams. **Blocks publishing: Yes**
5. **How does the historical sync duration work?** `historical_sync` has only `default_days: 365` and `configurable: true`. Three facts are missing: the values a reader can select, whether the duration can be changed after the Pipeline is created, and whether it applies to the `full_load` objects (`activities` and `users`). The answers decide whether the step needs a warning, and whether the Historical Data statement applies to every object. **Blocks publishing: Yes**
6. **Are the standard Hevo steps correct for this connector?** They come from the template, not from the inputs. See "Statements to confirm". **Blocks publishing: Yes**
7. **Who sets the rate limit, and what does it apply to?** `rate_limit.requests_per_minute` is `100`, but the configuration does not say whether Orbitly or Hevo sets it, or whether it applies per account, per user, or per API key. The page states only the value and what Hevo does at the limit. **Blocks publishing: No**
8. **What are the labels of the buttons and fields for creating and copying an API key in Orbitly?** The notes give the location (Admin > Integrations > API Keys), but not the controls on that page. Step 3 of "Creating an API Key" describes the action without labels. **Blocks publishing: No**
9. **Why does the `users` object use Full Load?** The notes give a reason for `activities` only. The page gives no reason for `users`. **Blocks publishing: No**

## Status

| ID | Question | Blocks publishing | Status | Answer and source |
| --- | --- | --- | --- | --- |
| Q1 | Release stage, and additional prerequisites | Yes | Open | - |
| Q2 | Name of the column that flags deleted rows | Yes | Open | - |
| Q3 | Screens and labels for each authentication method | Yes | Open | - |
| Q4 | Whether the 60-minute default applies to all teams, and the maximum | Yes | Open | - |
| Q5 | Historical sync duration: values, later changes, and objects | Yes | Open | - |
| Q6 | Whether the standard Hevo steps are correct | Yes | Open | - |
| Q7 | Who sets the rate limit, and what it applies to | No | Open | - |
| Q8 | Labels for creating an API key in Orbitly | No | Open | - |
| Q9 | Reason that `users` uses Full Load | No | Open | - |

## Discrepancies

The configuration and the notes do not conflict with each other. There is one conflict with standard Hevo text:

| Topic | Input | Standard Hevo text | Question |
| --- | --- | --- | --- |
| Default ingestion frequency | `default_frequency_minutes: 60` (`inputs/orbitly_crm.yaml`, line 34) | "a default of 6 hours for teams created after Release 2.21" (the skill's `references/house-style.md`, describing the shared Ingestion and Loading Frequency page) | Q4 |

The page uses the value from the configuration.

## Statements to confirm

| Statement on the page | Why it needs confirmation |
| --- | --- |
| The introduction: "You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse." | Standard Hevo text from the template. |
| "An active Orbitly CRM account from which data is to be ingested exists." | Standard Hevo text from the template. |
| The Hevo roles in Prerequisites | Standard Hevo text from the template. |
| The steps, page names, field names, and buttons in "Configuring Orbitly CRM as a Source", such as **Historical Sync Duration** and **Test & Continue** | Standard Hevo text from the template. The inputs describe no Hevo screens (Q3, Q6). |
| "If you authenticate using an API key, your Orbitly CRM account is on the Enterprise plan" | Interpretation of `requires_plan: Enterprise`: the plan is taken to be the reader's Orbitly plan, not a Hevo plan. |
| "Log in to your Orbitly CRM account." and "Copy it and save it in a secure location like any other password." | Template step and standard advice. The notes say only where the key is created and that it is shown once. |
| "Hevo uses the `crm.objects.read` and `crm.schemas.read` scopes." | Interpretation of `auth.oauth2.scopes` (Q3). |
| "Hevo ingests historical data for the historical sync duration that you specify while configuring the Source." | Interpretation of `historical_sync.configurable: true` (Q5). |
| "Hevo ingests new and updated records for the `contacts` and `deals` objects, using the `updated_at` field." | Interpretation of `replication: incremental` and `cursor_field`. |
| "Hevo ingests all the data in the `activities` and `users` objects in every run of the Pipeline." | Interpretation of `replication: full_load`. |
| "The following is the list of tables (objects) that are created at the Destination when you run the Pipeline" | Standard Hevo text from the template. |
| "Hevo does not flag deleted records for the `activities` and `users` objects." | Interpretation: neither object is in `deletes.supported_objects`. |
