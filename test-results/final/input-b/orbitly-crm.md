# Orbitly CRM

You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse.

You can authenticate your Orbitly CRM account with Hevo using OAuth.
<!-- ENG-QUESTION: Q1. auth.methods also lists api_key, but there is no auth.api_key block. Is API key authentication supported? If yes, what does it require, and how does a user create a key? -->

## Prerequisites

- An active Orbitly CRM account from which data is to be ingested exists.
- The `crm.objects.read` scope is available to authorize Hevo on your Orbitly CRM account using OAuth.
  <!-- ENG-QUESTION: Q9. The list of OAuth scopes changed from the previous configuration. Is the current list complete? -->
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

## Configuring Orbitly CRM as a Source

Perform the following steps to configure Orbitly CRM as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Orbitly CRM.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. Authorize Hevo to access your Orbitly CRM account using OAuth.
   <!-- ENG-QUESTION: Q8. What are the exact steps, page names, and button labels for OAuth authorization? Does the user need a specific Orbitly CRM role? -->
6. On the **Configure your Orbitly CRM Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
   <!-- ENG-QUESTION: Q7. historical_sync is missing. Can the user set a historical sync duration here? If yes, what is the default? -->
7. Click **Test & Continue**.
8. Proceed to configuring the data ingestion and setting up the Destination.

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| TBC | TBC |

<!-- ENG-QUESTION: Q2. sync.default_frequency_minutes is lower than sync.min_frequency_minutes. What are the correct values, and does the default apply to all teams? -->

<!-- ENG-QUESTION: Q7. historical_sync is missing. Does Hevo ingest historical data for this Source, and for what duration? -->

- **Incremental Data**: Hevo ingests new and updated records for the `contacts` and `deals` objects. For the `deals` object, Hevo uses the `updated_at` field to identify these records.
  <!-- ENG-QUESTION: Q6. objects.contacts has no cursor_field. Which field does Hevo use for contacts? -->

<!-- ENG-QUESTION: Q4. The deletes block is missing. What happens in the Destination when a record is deleted in Orbitly CRM, and for which objects? -->

## Data Model

The following is the list of tables (objects) that are created at the Destination when you run the Pipeline:

| Object | Mode | Primary Key | Cursor Field |
| --- | --- | --- | --- |
| `contacts` | Incremental | `id` | TBC |
| `deals` | Incremental | TBC | `updated_at` |

<!-- ENG-QUESTION: Q3. The list of objects is shorter than in the previous configuration. Is the current list complete? -->

<!-- ENG-QUESTION: Q5. objects.deals has no primary_key. What is it? -->

<!-- ENG-QUESTION: Q6. objects.contacts has no cursor_field. What is it? -->

## Source Considerations

<!-- ENG-QUESTION: Q10. rate_limit is commented out. Does a rate limit apply? If yes, what is it, and what does Hevo do when it is reached? -->

## Limitations

<!-- ENG-QUESTION: Q11. The inputs do not state any limitations. What are the known limitations of this Source? -->

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| TBC | NA | New document. |
