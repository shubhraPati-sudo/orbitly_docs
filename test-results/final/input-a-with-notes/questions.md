# Questions for engineering: Orbitly CRM

Inputs: `inputs/orbitly_crm.yaml` (configuration) and `inputs/orbitly_ticket_notes.md` (notes). No previous configuration was available, so removed or changed settings were not checked.

## Questions

1. **Is this connector GA, in beta, or in Early Access, and does it need any additional prerequisites?** Neither input gives a release stage. The page makes no statement about it. If the connector is not GA, the page needs a note, and Prerequisites may be incomplete. **Blocks publishing: Yes**
2. **Does the 60-minute default ingestion frequency apply to all teams?** `sync.default_frequency_minutes` is `60`, which differs from the shared Hevo page (see "Discrepancies"). Also, what are the maximum frequency and the custom range? The configuration gives neither, so the frequency table omits them. **Blocks publishing: Yes**
3. **What is the final name of the column that flags deleted rows?** The notes say that the name "is still being finalized". The page says that rows are flagged, but does not name the column, so readers cannot filter on it. **Blocks publishing: Yes**
4. **What are the page names, field labels, and buttons for each authentication method?** `auth.methods` lists `oauth2` and `api_key`, but neither input describes the Hevo screens. Step 5 of the configuration section describes the action without naming any UI element. **Blocks publishing: Yes**
5. **Is "Enterprise" an Orbitly plan, and does OAuth have a plan requirement?** `auth.api_key.requires_plan` is `Enterprise`, but does not say whose plan it is. `auth.oauth2` has no plan setting. The page says that the Orbitly CRM account must be on the Enterprise plan for API key authentication, and states no plan for OAuth. **Blocks publishing: Yes**
6. **Does the historical sync duration also apply to `activities` and `users`?** `historical_sync.default_days` is `365` for the whole connector, but these two objects use `full_load`. The inputs do not say whether Full Load ingests all their data or only the selected duration. The page does not say either. **Blocks publishing: Yes**
7. **Which historical sync durations can the user select, and can the value be changed after the Pipeline is created?** `historical_sync.configurable` is `true`, with no options or timing. The answer decides whether the step needs a list of values or a warning. **Blocks publishing: Yes**
8. **Are the standard Hevo steps correct for this connector?** They come from the template. See "Statements to confirm". **Blocks publishing: Yes**
9. **Do the two OAuth scopes cover all four objects?** `auth.oauth2.scopes` lists `crm.objects.read` and `crm.schemas.read`, but does not map them to objects. The page lists the scopes only. **Blocks publishing: No**
10. **What does the rate limit apply to: an account, an API key, or a Pipeline?** `rate_limit.requests_per_minute` is `100`, with no scope. The page gives the number only. **Blocks publishing: No**
11. **Why does `users` use Full Load?** The notes give a reason for `activities` only. The page gives no reason for `users`. **Blocks publishing: No**

## Discrepancies

The configuration and the notes do not contradict each other. There is one conflict with standard Hevo text:

- **Default ingestion frequency** (question 2)
  - Configuration: `default_frequency_minutes: 60`
  - Shared Ingestion and Loading Frequency page, as quoted in this skill's house style (the live page was not opened for this draft): "a default of 6 hours for teams created after Release 2.21"
  - The page uses the configuration value, 60 minutes.

## Statements to confirm

| Statement on the page | Why it needs confirmation |
| --- | --- |
| The steps, page names, and buttons in "Configuring Orbitly CRM as a Source", such as **Test & Continue** and **Historical Sync Duration** | Standard Hevo text from the template. The inputs describe no Hevo screens. |
| The Hevo roles in Prerequisites, and their links | Standard Hevo text from the template. The Team Administrator and Pipeline Administrator links both go to the same `#administrator` anchor. |
| "...to the Destination database or data warehouse", "An active Orbitly CRM account ... exists", and the sentence that introduces the Data Model table | Standard Hevo text from the template. |
| "...your Orbitly CRM account is on the Enterprise plan" | Interpretation of `requires_plan: Enterprise`. See question 5. |
| "Log in to your Orbitly CRM account." and "...so copy it at this point and save it." | The first is template text. The second is advice based on the note that the key is shown only once. |
| "The OAuth scopes are `crm.objects.read` and `crm.schemas.read`." | Taken from `auth.oauth2.scopes`. Confirm that readers need to see the scopes. |
| "Hevo ingests historical data for the duration that you specify while configuring the Source." | Interpretation of `historical_sync.configurable: true`. See questions 6 and 7. |
| "Hevo ingests new and updated records for the `contacts` and `deals` objects, using the `updated_at` field." | Interpretation of `replication: incremental` and `cursor_field: updated_at`. |
| "The API rate limit is 100 requests per minute." | Interpretation: `rate_limit` does not say that it refers to API requests. |
| "Hevo does not flag deleted records for the `activities` and `users` objects." | Interpretation: these objects are not in `deletes.supported_objects`. |
| "Orbitly CRM" for the product, and "Orbitly" for the account admin and the API | The configuration uses "Orbitly CRM", and the notes use "Orbitly". Confirm that they are the same product and account. |
