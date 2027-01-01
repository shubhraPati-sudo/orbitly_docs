# Orbitly CRM

You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse.

You can authenticate your Orbitly CRM account with Hevo using OAuth.
<!-- ENG-QUESTION: Is API key authentication supported? auth.methods lists api_key, but there is no auth.api_key block. -->

## Prerequisites

- An active Orbitly CRM account from which data is to be ingested exists.
- Your Orbitly CRM account can grant Hevo the `crm.objects.read` scope.
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

<!-- ENG-QUESTION: Is a specific Orbitly CRM plan or user role needed to authorize Hevo? -->

## Configuring Orbitly CRM as a Source

Perform the following steps to configure Orbitly CRM as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Orbitly CRM.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. Authorize Hevo to access your Orbitly CRM account using OAuth.
   <!-- ENG-QUESTION: What are the exact screens and button labels for OAuth authorization? -->
6. On the **Configure your Orbitly CRM Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
   <!-- ENG-QUESTION: Is there a historical sync duration setting on this page? historical_sync is missing. -->
7. Click **Test & Continue**.
8. Proceed to configuring the data ingestion and setting up the Destination.

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| TBC | TBC |

<!-- ENG-QUESTION: What are the default and minimum ingestion frequencies? The configured default is lower than the configured minimum. -->

- **Incremental Data**: Hevo ingests new and updated records for the `contacts` and `deals` objects. For the `deals` object, Hevo identifies these records using the `updated_at` field.

<!-- ENG-QUESTION: Which cursor field does Hevo use for the contacts object? -->
<!-- ENG-QUESTION: Does Hevo ingest historical data, and for what duration? historical_sync is missing. -->
<!-- ENG-QUESTION: What happens in the Destination when a record is deleted in Orbitly CRM? deletes is missing. -->

## Data Model

The following is the list of tables (objects) that are created at the Destination when you run the Pipeline:

| Object | Mode | Primary Key | Cursor Field |
| --- | --- | --- | --- |
| `contacts` | Incremental | `id` | TBC |
| `deals` | Incremental | TBC | `updated_at` |

<!-- ENG-QUESTION: What is the primary key of the deals object? -->

## Source Considerations

<!-- ENG-QUESTION: What is the API rate limit, and what does Hevo do when it is reached? rate_limit is commented out. -->

## Limitations

<!-- ENG-QUESTION: What are the known limitations of this Source? The configuration states none. -->

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| TBC | NA | New document. |
