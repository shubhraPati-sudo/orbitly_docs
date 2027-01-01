# Orbitly CRM

You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse.

You can authenticate your Orbitly CRM account with Hevo using OAuth or an API key.

## Prerequisites

- An active Orbitly CRM account from which data is to be ingested exists.
- If you want to authenticate using an API key, the Enterprise plan is required.
  <!-- ENG-QUESTION: Is Enterprise an Orbitly CRM plan or a Hevo plan? -->
- If you want to authenticate using an API key, the key is available.
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

<!-- ENG-QUESTION: Is this connector GA, in beta, or in Early Access? Does it need any additional prerequisites? -->
<!-- ENG-QUESTION: Where in Orbitly CRM does a user create or find the API key, and who can do this? -->

## Configuring Orbitly CRM as a Source

Perform the following steps to configure Orbitly CRM as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Orbitly CRM.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. Authenticate Hevo on your Orbitly CRM account using one of the following methods:
   - OAuth: Authorize Hevo to access your Orbitly CRM account. The OAuth scopes are `crm.objects.read` and `crm.schemas.read`.
     <!-- ENG-QUESTION: What are the OAuth screens and buttons, and which Orbitly CRM role or permission does the authorizing user need? -->
   - API key: Specify your Orbitly CRM API key.
     <!-- ENG-QUESTION: How does the user select this method, on which page is the key entered, and what is the field label? -->
6. On the **Configure your Orbitly CRM Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
   - **Historical Sync Duration**: The duration for which you want to ingest existing data from the Source. Default duration: 365 days.
     <!-- ENG-QUESTION: Which values can the user select, and can the value be changed after the Pipeline is created? -->
7. Click **Test & Continue**.
8. Proceed to configuring the data ingestion and setting up the Destination.

<!-- ENG-QUESTION: Are these standard Hevo steps, page names, field names, and buttons correct for this connector? -->

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| 60 minutes | 30 minutes |

<!-- ENG-QUESTION: Does the default of 60 minutes apply to all teams? The shared Hevo frequency page gives 6 hours for teams created after Release 2.21. -->

- **Historical Data**: Hevo ingests historical data for the configured historical sync duration.
  <!-- ENG-QUESTION: Does the historical sync duration apply to the Full Load objects, activities and users? -->
- **Incremental Data**: Hevo ingests new and updated records for the `contacts` and `deals` objects, using the `updated_at` field.
- **Full Load Data**: Hevo ingests all the data in the `activities` and `users` objects in every run of the Pipeline.

### Deleted Records

When you delete a record from the `contacts` or `deals` object in Orbitly CRM, Hevo retains the row in the Destination and flags it as deleted.
<!-- ENG-QUESTION: What is the name of the column that flags deleted rows, and what value does it contain? -->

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

## Limitations

- Hevo does not flag deleted records for the `activities` and `users` objects.

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| TBC | NA | New document. |
