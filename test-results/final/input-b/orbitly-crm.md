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
