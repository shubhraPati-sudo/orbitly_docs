# Orbitly CRM

You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse.

You can authenticate your Orbitly CRM account with Hevo using OAuth or an API key.
<!-- ENG-QUESTION: auth.methods lists api_key, but the auth.api_key block was removed. Is API key authentication still supported? If not, every mention of an API key must be removed from this page. -->

## Prerequisites

- An active Orbitly CRM account from which data is to be ingested exists.
- An API key is available, if you want to authenticate using an API key.
  <!-- ENG-QUESTION: Does API key authentication require a specific Orbitly CRM plan? Who can create a key, and where in Orbitly CRM? -->
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

<!-- ENG-QUESTION: Is this connector GA, in beta, or in Early Access? Does it need any additional prerequisites? -->

## Configuring Orbitly CRM as a Source

Perform the following steps to configure Orbitly CRM as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Orbitly CRM.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. Authenticate your Orbitly CRM account using one of the following methods:
   - OAuth: Authorize Hevo to access your Orbitly CRM account with the `crm.objects.read` scope.
     <!-- ENG-QUESTION: Was the second OAuth scope removed intentionally? Is crm.objects.read sufficient for every object on this page? -->
   - API key: Provide the API key for your Orbitly CRM account.
   <!-- ENG-QUESTION: What are the pages, buttons, and field labels for each authentication method? Does a user need a specific Orbitly CRM role to authorize Hevo? -->
6. On the **Configure your Orbitly CRM Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
   <!-- ENG-QUESTION: historical_sync was removed. Does this page have a historical sync setting? If so, what is the default duration, and can the user change it? -->
7. Click **Test & Continue**.
8. Proceed to configuring the data ingestion and setting up the Destination.

<!-- ENG-QUESTION: Are these standard Hevo steps, page names, and buttons correct for this connector? -->

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| TBC | TBC |

<!-- ENG-QUESTION: sync.default_frequency_minutes is lower than sync.min_frequency_minutes. What are the correct default and minimum values? Does the default apply to all teams? -->

<!-- ENG-QUESTION: historical_sync was removed. Does Hevo ingest historical data for this connector? If so, for what duration? -->

- **Incremental Data**: Hevo ingests data incrementally for the `contacts` and `deals` objects. For the `deals` object, Hevo ingests new and updated records using the `updated_at` field.
  <!-- ENG-QUESTION: contacts is incremental, but its cursor_field was removed. Which field does Hevo use for contacts? -->

<!-- ENG-QUESTION: The deletes block was removed. Does Hevo capture deleted records for this connector? If so, for which objects, and how do they appear in the Destination? -->

## Data Model

The following is the list of tables (objects) that are created at the Destination when you run the Pipeline:

| Object | Mode | Primary Key | Cursor Field |
| --- | --- | --- | --- |
| `contacts` | Incremental | `id` | TBC |
| `deals` | Incremental | TBC | `updated_at` |

<!-- ENG-QUESTION: The primary_key of deals was removed. What is the primary key of deals? -->
<!-- ENG-QUESTION: The activities object was removed from the configuration. Is this intentional? -->
<!-- ENG-QUESTION: The users object was removed from the configuration. Is this intentional? -->

## Source Considerations

<!-- ENG-QUESTION: rate_limit is commented out. Does a rate limit apply? If so, what is the limit, and what does Hevo do when it is reached? -->

## Limitations

<!-- ENG-QUESTION: The configuration does not state any limitations. What are the limitations of this connector, if any? -->

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| TBC | NA | New document. |
