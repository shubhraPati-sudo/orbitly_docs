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
