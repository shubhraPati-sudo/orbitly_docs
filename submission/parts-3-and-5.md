# Orbitly CRM assignment: Parts 3 and 5

- [Part 3: Test the skill](#part-3-test-the-skill)
  - [Actual outputs and validator results](#actual-outputs-and-validator-results)
- [Part 5: Review of the AI draft](#part-5-review-of-the-ai-draft)
- [Questions for engineering](#questions-for-engineering)
- [How AI was used](#how-ai-was-used)

# Part 3: Test the skill

These are the results from the current version of the skill, which was updated after a human review. See the [skill review log](skill-review-log.md).

Each run used headless Claude Code (`claude -p "/draft-source-page <config>"`) in a separate folder that held only the skill and that run's inputs. No run could see Input D or another run's output.

| Input | What the skill did | Draft check | Publish check | Actual output |
| --- | --- | --- | --- | --- |
| A | Drafted a full page. Raised the missing API key steps and admin roles as questions. | PASS, 1 gap | FAIL: 11 open comments, `TBC` date | [Folder](../test-results/final/input-a/) |
| A with notes (E) | Drafted a full page with API key steps. Did not name the undecided flag column. | PASS, 1 gap | FAIL: 9 open comments, `TBC` date | [Folder](../test-results/final/input-a-with-notes/) |
| B | Drafted a partial page. Published neither conflicting frequency, and used `TBC` for missing keys. | PASS, 8 gaps | FAIL: 18 open comments, `TBC` cells | [Folder](../test-results/final/input-b/) |
| C | Stopped, and wrote no page, because the input is a Destination. | Input rejected (exit code 2) | Not applicable | [Folder](../test-results/final/input-c/) |

The full outputs for Inputs A, B, and C are [below](#actual-outputs-and-validator-results).

One gap is common to all three drafts: the configuration does not state a release stage.

The publish check also fails on unanswered questions and input gaps.

The publish failures are intended. A draft can pass only the draft check while engineering questions are open.

## Actual outputs and validator results

The outputs are shown as the skill wrote them. Select a line to open the page or the questions. The first validator command checks the draft, and the second is the publish check.

### Input A: complete configuration

Configuration: [`inputs/orbitly_crm.yaml`](../inputs/orbitly_crm.yaml)

The draft passes. The publish check fails, because engineering has not answered the questions.

<details>
<summary>Actual output: draft page</summary>

````markdown
# Orbitly CRM

You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse.

You can authenticate your Orbitly CRM account with Hevo using OAuth or an API key.

## Prerequisites

- An active Orbitly CRM account from which data is to be ingested exists.
- If you want to authenticate using an API key, your Orbitly CRM account is on the Enterprise plan, and an API key is available.
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

<!-- ENG-QUESTION Q1: Is this connector GA, in beta, or in Early Access? Does it need any additional prerequisites? -->

<!-- ENG-QUESTION Q2: Where in Orbitly CRM does a user create an API key, and who can create one? The "Creating an API Key" section belongs here. -->

<!-- ENG-QUESTION Q4: Which Orbitly CRM role or plan, if any, does a user need to authorize Hevo through OAuth? -->

## Configuring Orbitly CRM as a Source

Perform the following steps to configure Orbitly CRM as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Orbitly CRM.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. Authenticate your Orbitly CRM account using one of the following methods:
   - OAuth: Authorize Hevo to access your Orbitly CRM account with the `crm.objects.read` and `crm.schemas.read` scopes.
   - API key: Provide the API key for your Orbitly CRM account.

   <!-- ENG-QUESTION Q3: On which page does the reader choose the method, and what are the exact labels and clicks for OAuth and for the API key? -->
6. On the **Configure your Orbitly CRM Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
   - **Historical Sync Duration**: The duration for which you want to ingest existing data from the Source. Default duration: 365 days.
     <!-- ENG-QUESTION Q7: Which values can the reader set, and can the value be changed after the Pipeline is created? -->
7. Click **Test & Continue**.
8. Proceed to configuring the data ingestion and setting up the Destination.

<!-- ENG-QUESTION Q5: Are these standard Hevo steps, page names, and buttons correct for this connector? -->

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| 60 minutes | 30 minutes |

<!-- ENG-QUESTION Q6: Does the 60-minute default apply to all teams? What are the maximum frequency and the custom range? -->

- **Historical Data**: Hevo ingests historical data for the selected historical sync duration.
  <!-- ENG-QUESTION Q8: Does the historical sync duration apply to the Full Load objects, `activities` and `users`? -->
- **Incremental Data**: Hevo ingests new and updated records for the `contacts` and `deals` objects, using the `updated_at` field.
- **Full Load Data**: Hevo ingests all the data in the `activities` and `users` objects in every run of the Pipeline.

### Deleted Records

When you delete a record from the `contacts` or `deals` object in Orbitly CRM, Hevo retains the row in the Destination and flags it as deleted.

<!-- ENG-QUESTION Q9: What is the name of the column that flags deleted rows, and what value does it have for a deleted row? -->

## Data Model

The following is the list of tables (objects) that are created at the Destination when you run the Pipeline:

| Object | Mode | Primary Key | Cursor Field |
| --- | --- | --- | --- |
| `contacts` | Incremental | `id` | `updated_at` |
| `deals` | Incremental | `id` | `updated_at` |
| `activities` | Full Load | `id` | - |
| `users` | Full Load | `id` | - |

## Source Considerations

- The API rate limit is 100 requests per minute. When this limit is reached, Hevo backs off and retries.
  <!-- ENG-QUESTION Q11: Does Orbitly CRM set this limit, or does Hevo? Does it apply per account, per user, or per API key? -->

## Limitations

- Hevo does not flag deleted records for the `activities` and `users` objects.
  <!-- ENG-QUESTION Q10: Is this correct, and what happens in the Destination to a row whose record is deleted from these objects? -->

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| TBC | NA | New document. |
````

</details>

<details>
<summary>Actual output: questions for engineering</summary>

````markdown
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
````

</details>

**Validator result:**

```text
$ validate_draft.py --config inputs/orbitly_crm.yaml --draft test-results/final/input-a/orbitly-crm.md --questions test-results/final/input-a/questions.md
GAP    The release stage is not stated. Ask whether the connector is GA, beta, or Early Access, and whether it needs additional prerequisites.
PASS (draft mode): 0 error(s), 1 input gap(s).
exit code: 0

$ validate_draft.py --config inputs/orbitly_crm.yaml --draft test-results/final/input-a/orbitly-crm.md --questions test-results/final/input-a/questions.md --publish
GAP    The release stage is not stated. Ask whether the connector is GA, beta, or Early Access, and whether it needs additional prerequisites.
ERROR  [publish] Blocking questions are still open: Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10.
ERROR  [publish] 1 input gap(s) are unresolved. Add the facts to the configuration or the notes.
ERROR  [publish] 11 ENG-QUESTION comment(s) are still open.
ERROR  [publish] The page still has TBC values.
FAIL (publish mode): 4 error(s), 1 input gap(s).
exit code: 1
```

### Input B: configuration with problems

Configuration: [`inputs/orbitly_crm_revised.yaml`](../inputs/orbitly_crm_revised.yaml)

The draft passes because it leaves out or marks as `TBC` everything that Input B does not support. The `GAP`, `REMOVED`, and `CHANGED` lines are the problems that the script found in the input.

<details>
<summary>Actual output: draft page</summary>

````markdown
# Orbitly CRM

You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse.

You can authenticate your Orbitly CRM account with Hevo using OAuth or an API key.
<!-- ENG-QUESTION Q1: Is API key authentication supported? auth.methods lists it, but there is no auth.api_key block. -->

## Prerequisites

- An active Orbitly CRM account from which data is to be ingested exists.
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

<!-- ENG-QUESTION Q1: If API key authentication is supported, what does it require, and where does the reader create the key? -->
<!-- ENG-QUESTION Q11: Is this connector GA, in beta, or in Early Access? Does it need any additional prerequisites? -->

## Configuring Orbitly CRM as a Source

Perform the following steps to configure Orbitly CRM as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Orbitly CRM.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. Authenticate your Orbitly CRM account with Hevo using one of the following methods:
   - OAuth: Authorize Hevo to access your Orbitly CRM account with the `crm.objects.read` scope.
     <!-- ENG-QUESTION Q10: Is this list of scopes complete? -->
   - API key: Provide your Orbitly CRM API key.
     <!-- ENG-QUESTION Q1: Is this method supported, and what is the label of the field? -->
6. On the **Configure your Orbitly CRM Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
     <!-- ENG-QUESTION Q9: Does this page have a historical sync setting? historical_sync is missing. -->
7. Click **Test & Continue**.
8. Proceed to configuring the data ingestion and setting up the Destination.

<!-- ENG-QUESTION Q13: Are these standard Hevo steps, page names, and buttons correct for this connector? What does the reader click to authenticate? -->

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| TBC | TBC |

<!-- ENG-QUESTION Q2: What are the default and minimum ingestion frequencies? The configured default is lower than the configured minimum. -->
<!-- ENG-QUESTION Q12: Does the default ingestion frequency apply to all teams? -->

<!-- ENG-QUESTION Q9: Does Hevo ingest historical data for this connector? historical_sync is missing. -->

- **Incremental Data**: Hevo ingests new and updated records for the `contacts` and `deals` objects. For the `deals` object, Hevo uses the `updated_at` field.
  <!-- ENG-QUESTION Q3: Which cursor field does Hevo use for contacts? -->

<!-- ENG-QUESTION Q7: How does Hevo handle records that are deleted in the Source? The deletes setting is missing. -->

## Data Model

The following is the list of tables (objects) that are created at the Destination when you run the Pipeline:

| Object | Mode | Primary Key | Cursor Field |
| --- | --- | --- | --- |
| `contacts` | Incremental | `id` | TBC |
| `deals` | Incremental | TBC | `updated_at` |

<!-- ENG-QUESTION Q3: What is the cursor field of contacts? -->
<!-- ENG-QUESTION Q4: What is the primary key of deals? -->
<!-- ENG-QUESTION Q5: Is this object list complete? See Q5 in questions.md. -->
<!-- ENG-QUESTION Q6: Is this object list complete? See Q6 in questions.md. -->

## Source Considerations

<!-- ENG-QUESTION Q8: rate_limit is commented out. Is there an API rate limit, and what does Hevo do when it is reached? -->

## Limitations

<!-- ENG-QUESTION Q14: What are the limitations of this connector? The configuration states none. -->

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| TBC | NA | New document. |
````

</details>

<details>
<summary>Actual output: questions for engineering</summary>

````markdown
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
````

</details>

**Validator result:**

```text
$ validate_draft.py --config inputs/orbitly_crm_revised.yaml --baseline inputs/orbitly_crm.yaml --draft test-results/final/input-b/orbitly-crm.md --questions test-results/final/input-b/questions.md
GAP    auth.methods lists 'api_key', but there is no auth.api_key block.
GAP    objects.contacts is incremental but has no cursor_field.
GAP    objects.deals has no primary_key.
GAP    deletes is missing.
GAP    rate_limit is commented out.
GAP    historical_sync is missing.
GAP    The release stage is not stated. Ask whether the connector is GA, beta, or Early Access, and whether it needs additional prerequisites.
GAP    sync.default_frequency_minutes (15) is lower than sync.min_frequency_minutes (30). Publish neither value until this is resolved.
CHANGED  auth.oauth2.scopes: ['crm.objects.read', 'crm.schemas.read'] -> ['crm.objects.read']
REMOVED  auth.api_key.header (was X-Orbitly-Key)
REMOVED  auth.api_key.requires_plan (was Enterprise)
REMOVED  objects.contacts.cursor_field (was updated_at)
REMOVED  objects.deals.primary_key (was id)
REMOVED  objects.activities (was present)
REMOVED  objects.activities.primary_key (was id)
REMOVED  objects.activities.replication (was full_load)
REMOVED  objects.users (was present)
REMOVED  objects.users.primary_key (was id)
REMOVED  objects.users.replication (was full_load)
REMOVED  deletes.supported_objects (was ['contacts', 'deals'])
REMOVED  deletes.method (was soft_delete_flag)
REMOVED  rate_limit.requests_per_minute (was 100)
REMOVED  rate_limit.on_limit (was backoff_and_retry)
CHANGED  sync.default_frequency_minutes: 60 -> 15
REMOVED  historical_sync.default_days (was 365)
REMOVED  historical_sync.configurable (was True)
PASS (draft mode): 0 error(s), 8 input gap(s).
exit code: 0

$ validate_draft.py --config inputs/orbitly_crm_revised.yaml --baseline inputs/orbitly_crm.yaml --draft test-results/final/input-b/orbitly-crm.md --questions test-results/final/input-b/questions.md --publish
GAP    auth.methods lists 'api_key', but there is no auth.api_key block.
GAP    objects.contacts is incremental but has no cursor_field.
GAP    objects.deals has no primary_key.
GAP    deletes is missing.
GAP    rate_limit is commented out.
GAP    historical_sync is missing.
GAP    The release stage is not stated. Ask whether the connector is GA, beta, or Early Access, and whether it needs additional prerequisites.
GAP    sync.default_frequency_minutes (15) is lower than sync.min_frequency_minutes (30). Publish neither value until this is resolved.
CHANGED  auth.oauth2.scopes: ['crm.objects.read', 'crm.schemas.read'] -> ['crm.objects.read']
REMOVED  auth.api_key.header (was X-Orbitly-Key)
REMOVED  auth.api_key.requires_plan (was Enterprise)
REMOVED  objects.contacts.cursor_field (was updated_at)
REMOVED  objects.deals.primary_key (was id)
REMOVED  objects.activities (was present)
REMOVED  objects.activities.primary_key (was id)
REMOVED  objects.activities.replication (was full_load)
REMOVED  objects.users (was present)
REMOVED  objects.users.primary_key (was id)
REMOVED  objects.users.replication (was full_load)
REMOVED  deletes.supported_objects (was ['contacts', 'deals'])
REMOVED  deletes.method (was soft_delete_flag)
REMOVED  rate_limit.requests_per_minute (was 100)
REMOVED  rate_limit.on_limit (was backoff_and_retry)
CHANGED  sync.default_frequency_minutes: 60 -> 15
REMOVED  historical_sync.default_days (was 365)
REMOVED  historical_sync.configurable (was True)
ERROR  [publish] Blocking questions are still open: Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12, Q13, Q14.
ERROR  [publish] 8 input gap(s) are unresolved. Add the facts to the configuration or the notes.
ERROR  [publish] 18 ENG-QUESTION comment(s) are still open.
ERROR  [publish] The page still has TBC values.
FAIL (publish mode): 4 error(s), 8 input gap(s).
exit code: 1
```

### Input C: Destination configuration

Configuration: [`inputs/lumen_warehouse.yaml`](../inputs/lumen_warehouse.yaml)

The skill stops, because it drafts Source pages only.

**Actual output** (Claude's response; no page was written):

````markdown
I didn't draft a page, because `inputs/lumen_warehouse.yaml` describes a Destination and this skill only drafts Source pages. The input check stopped with exit code 2:

```
INPUT REJECTED: 'type' is 'destination', not 'source'. This skill drafts Source pages only.
```

The rest of the file also describes a Destination. Line 3 sets `type: destination`, and the only other settings besides the name and `key_pair` authentication are for loading data (`mode: merge`, `batch_size_mb: 100`). It has nothing a Source page could be built from, such as objects or ingestion settings, so changing `type` to `source` wouldn't fix it.

No files were created or changed.

**What you can do next:**
- **If you wanted a Source page:** send me the path to the Source configuration. `lumen_warehouse.yaml` is the only file in `inputs/`. If Lumen Warehouse is also offered as a Source, engineering would need to supply that configuration.
- **If you wanted a Destination page:** this skill's template and checks don't cover it, so you'd need a Destination template or process.
````

**Validator result:**

```text
$ validate_draft.py --config inputs/lumen_warehouse.yaml --check-input
INPUT REJECTED: 'type' is 'destination', not 'source'. This skill drafts Source pages only.
exit code: 2
```

The run on Input A with the engineering notes is the starting point for Part 4. Its output is in [`test-results/final/input-a-with-notes/`](../test-results/final/input-a-with-notes/).

## Problems found in Input B

| Problem in the input | What the page does |
| --- | --- |
| The default frequency (15) is lower than the minimum (30). | Shows `TBC` for both. |
| `api_key` is listed as a method but has no settings. | Lists both methods, gives no API key steps or plan, and asks whether the method is still supported. |
| `contacts` is incremental but has no cursor field. | Shows `TBC`. |
| `deals` has no primary key. | Shows `TBC`. |
| `rate_limit` is commented out. | Treats it as absent. Does not publish 100. |
| `deletes` and `historical_sync` are missing. | Says nothing about either, and asks. |
| `activities`, `users`, and the `crm.schemas.read` scope are gone, compared with Input A. | Does not mention them on the page, and asks whether the removal is intentional. |

## A failure, and the fix

**Failure.** In the first version, the Input B run drafted a tidy page with two objects, and the validator passed it. Neither the page nor its 11 questions mentioned that `activities`, `users`, and a scope had disappeared since Input A. A checker that compares a draft only with its own input cannot see what the input itself has lost. If this page had replaced the existing one, two objects would have vanished from the documentation without anyone deciding that. See the [output before the fix](../test-results/before-fix/input-b/).

**Fix.**

1. The script has a new `--baseline <previous config>` option that lists every `REMOVED`, `CHANGED`, and `ADDED` setting.
2. `SKILL.md` tells Claude to look for a previous configuration of the same connector, and to ask about each removal. It may use the baseline only for questions, never as a source of facts for the page.

**Result.** With Input A as the baseline, the [new questions for Input B](../test-results/final/input-b/questions.md) ask whether `activities` and `users` were each removed intentionally, and mark both questions as blocking. The page still contains nothing from Input A.

Limit of this evidence: the first run did not have Input A in its folder, and each version of the skill was run once per input. Model output varies between runs.

## Smaller fixes from the same round

- **Publish check:** two questions in the first run on Input A with notes were only in `questions.md`, so the publish check could not see them. Each question now states whether it blocks publishing, and each blocking question needs a comment in the page.
- **Right number, wrong meaning:** planting errors in a good draft showed that the validator accepted "100 records" and "100 requests per second" because 100 is in the input. It now checks the unit and context of each number. These cases are in the [tests](../.claude/skills/draft-source-page/tests/test_validate_draft.py).

# Part 5: Review of the AI draft

**Verdict: do not publish.** The draft would lead readers to the wrong menu, give Enterprise-only instructions to every customer, and tell them that Hevo deletes data that it keeps. The validator reports [19 errors](../test-results/input-d-validator-output.txt). Comparing the draft with the inputs by hand found the rest.

## Factual errors

| # | The draft says | Why it is a problem | Correction |
| --- | --- | --- | --- |
| 1 | "Hevo deletes it from your Destination." | Input A uses `soft_delete_flag`, and both inputs say that rows are flagged. Readers would count deleted rows as active, or assume that personal data was erased. | Hevo retains the row in the Destination and flags it as deleted. |
| 2 | Deletes apply "to all objects." | `supported_objects` has only `contacts` and `deals`. | Limit the statement to `contacts` and `deals`. Under Limitations, say that Hevo does not flag deleted records for `activities` and `users`. |
| 3 | All four objects replicate incrementally. | `activities` and `users` are `full_load`. | `contacts` and `deals`: Incremental. `activities` and `users`: Full Load. |
| 4 | All four objects use `updated_at`. | The Orbitly API does not return `updated_at` for `activities`, and the configuration has no cursor field for `users`. | Name `updated_at` for `contacts` and `deals` only. Give the reason for `activities`. Give no reason for `users`, because none is stated. |
| 5 | "An Orbitly CRM account on any plan." | API key authentication requires the Enterprise plan. Other customers would fail partway through the setup. | If you authenticate using an API key, your account is on the Enterprise plan. |
| 6 | Settings > Developer > Tokens | The path is wrong. | **Admin** > **Integrations** > **API Keys** |
| 7 | "API token", "Create Token" | Orbitly calls it an API key. No input mentions a **Create Token** button. | Use "API key" throughout. Describe the action without naming a button. |
| 8 | "The minimum frequency is 15 minutes." | The minimum is 30 minutes. | Default: 60 minutes. Minimum: 30 minutes. |
| 9 | "1,000 API requests per minute" | The limit is 100. The draft overstates it by ten times. | 100 API requests per minute |
| 10 | "If the limit is exceeded, the Pipeline fails." | `on_limit` is `backoff_and_retry`. Readers would troubleshoot a failure that is not expected. | When the limit is reached, Hevo backs off and retries. |
| 11 | A link to "Troubleshooting Orbitly CRM" | The page does not exist. The address returned a 404 error on 2026-12-31. It is also not a working Markdown link. | Remove it. |

## Missing information

| # | What is missing | Why it matters | Correction |
| --- | --- | --- | --- |
| 12 | Only an account admin can create an API key. | Other users cannot complete the steps. | State it before the procedure. |
| 13 | The API key is shown only once. | A reader who leaves the page must create another key. | Warn the reader before the step that creates the key. |
| 14 | The user who authorizes OAuth must be an account admin. | Authorization by another user would not meet the requirement. | Add it to Prerequisites and to the OAuth step. |
| 15 | OAuth scopes | An admin who approves access should know what Hevo requests. | List `crm.objects.read` and `crm.schemas.read`. |
| 16 | Historical sync: 365 days by default, and configurable | Readers would not know how much past data to expect. | Add it to the configuration step and to Data Replication. |
| 17 | The default frequency | Readers would not know how often data is ingested unless they change it. | Add 60 minutes to the frequency table. |
| 18 | Primary keys and a per-object summary | Readers must work out each object's behavior from prose. | Add a Data Model table. |

## Structure and style

| # | Problem | Why it is a problem | Correction |
| --- | --- | --- | --- |
| 19 | The replication paragraph appears twice, the second time under Limitations. | It repeats an error, and it is not a limitation. | State it once, under Data Replication. |
| 20 | "Set the sync frequency" is a step in the Source setup. | No input places it there. The live pages that were read put frequency under Data Replication. | Move it to the frequency table. |
| 21 | "Complete the authorization" covers both methods. | OAuth and API key users do different things. | Give each method its own bullet. |
| 22 | The setup steps skip the standard Hevo navigation, the Destination type, and the Pipeline name. | Readers cannot follow them from start to finish. | Use the standard Hevo steps. |
| 23 | The Hevo role prerequisite, Source Considerations, and Revision History are missing, and headings differ from live pages. | The page does not match Hevo's other Source pages. | Follow the template. |

The draft gets two things right: it lists the correct four objects, and it does not invent a name for the flag column.

The complete correction is the Orbitly CRM page in the Part 4 pull request.

# Questions for engineering

**Answer before publishing**

1. **Is this connector GA, in beta, or in Early Access, and does it need any additional prerequisites?** No input says. If it is not GA, the page needs a note, and Prerequisites may be incomplete.
2. **How does a user choose and complete each authentication method in Hevo?** Please give the page names, field labels, and buttons for OAuth and for the API key, in order. The inputs describe no Hevo screens. The page uses the standard steps from live Source pages and general wording for authentication.
3. **Does the 60-minute default apply to all teams?** Hevo's [Ingestion and Loading Frequency](https://docs.hevodata.com/data-ingestion/ingestion-and-loading-frequency/) page gives a default of 6 hours for teams created after Release 2.21.
4. **What is the final name of the flag column, and what value marks a deleted row?** Hevo's shared documentation describes a standard column for deletes. Will Orbitly CRM use it? The page leaves the name out because the ticket says that it is undecided.
5. **Does the historical sync duration apply to `activities` and `users`?** Both are Full Load objects, and the configuration sets one duration for the whole connector.
6. **Can the historical sync duration be changed after the Pipeline is created, and which values can a user select?** `configurable: true` does not say. On the live HubSpot and Pipedrive pages, it cannot be changed.
7. **Whose plan is "Enterprise", and does OAuth need a plan?** `requires_plan` does not say whether it is an Orbitly or a Hevo plan. The page says Orbitly CRM. The configuration has no plan requirement for OAuth.
8. **Is Input B or Input A current?** Input B removes two objects, a scope, deletes, historical sync, and the Enterprise requirement, and its default frequency is lower than its minimum. The page uses Input A.

**Useful, but the page is correct without them**

9. What happens to `activities` and `users` rows in the Destination when the record is deleted in Orbitly CRM?
10. Does the limit of 100 requests per minute apply per account, per user, or per key? Do other integrations share it?
11. How many times does Hevo retry, and what does the user see if the retries do not succeed?
12. What happens to the Pipeline if the admin who authorized OAuth, or created the API key, leaves or loses the admin role?
13. What are the maximum frequency and the custom frequency range?
14. Why does `users` use Full Load?
15. Which release does this connector ship in, for the Revision History?

# How AI was used

- **Claude Code** read the live HubSpot, Pipedrive, and ActiveCampaign Source pages for house style, and drafted the skill, validator, tests, README, page edits, and this document.
- **Separate Claude Code runs** produced the skill outputs in `test-results/`. They are unedited, except that trailing spaces were removed from the responses.
- **Human review:** the repository owner reviewed the skill and the page, and asked for three drafting rules, eight content quality criteria, a stricter publish check, and a final check against the assignment brief. The [review history](https://github.com/shubhraPati-sudo/orbitly_docs/blob/assignment-orbitly-task2-page/submission/review-history.md) records each request and its effect.
- **Changes made after checking AI output** include the two sets of fixes in Part 3 and the page edits in the Part 4 pull request.
- **Facts checked outside the inputs:** every link in `verified-links.txt`, and the missing troubleshooting page.
