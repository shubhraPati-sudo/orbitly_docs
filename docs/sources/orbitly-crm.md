# Orbitly CRM

You can use Hevo Pipelines to replicate contacts, deals, activities, and users from your Orbitly CRM account to the Destination database or data warehouse.

You can authenticate your Orbitly CRM account with Hevo using OAuth or an API key.

## Prerequisites

- An active Orbitly CRM account from which data is to be ingested exists.
- The following requirement is met for your authentication method:
  - **OAuth**: The user who authorizes Hevo is an Orbitly account admin.
  - **API key**: Your Orbitly CRM account is on the Enterprise plan, and an Orbitly account admin has [created an API key](#creating-an-api-key).
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

<!-- ENG-QUESTION: Is this connector GA, in beta, or in Early Access? Does it need any additional prerequisites? -->
<!-- ENG-QUESTION: Is "Enterprise" (auth.api_key.requires_plan) an Orbitly plan? Does OAuth have a plan requirement? -->

## Creating an API Key

Skip this section if you authenticate using OAuth.

**Note**: Only an Orbitly account admin can create an API key. The key is shown only once, when it is created.

Perform the following steps to create an API key:

1. Log in to your Orbitly CRM account.
2. Go to **Admin** > **Integrations** > **API Keys**.
3. Create an API key.
4. Copy the API key, and save it.

## Configuring Orbitly CRM as a Source

Perform the following steps to configure Orbitly CRM as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Orbitly CRM.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. Authenticate your Orbitly CRM account using one of the following methods:
   - **OAuth**: As an Orbitly account admin, authorize Hevo to access your Orbitly CRM account. The OAuth scopes are `crm.objects.read` and `crm.schemas.read`.
   - **API key**: Specify the API key that you created.
   <!-- ENG-QUESTION: What are the page names, field labels, and buttons for selecting and completing each authentication method? -->
6. On the **Configure your Orbitly CRM Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
   - **Historical Sync Duration**: The duration for which you want to ingest historical data from the Source. Default duration: 365 days.
     <!-- ENG-QUESTION: Which values can the user select? Can the value be changed after the Pipeline is created? -->
7. Click **Test & Continue**.
8. Proceed to configuring the data ingestion and setting up the Destination.

<!-- ENG-QUESTION: Are these standard Hevo steps, page names, and buttons correct for this connector? -->

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| 60 minutes | 30 minutes |

<!-- ENG-QUESTION: Does the 60-minute default apply to all teams? The shared Hevo frequency page gives 6 hours for teams created after Release 2.21. What are the maximum frequency and the custom range? -->

- **Historical Data**: Hevo ingests historical data for the duration that you specify while configuring the Source.
  <!-- ENG-QUESTION: Does the historical sync duration also apply to the Full Load objects, activities and users? -->
- **Incremental Data**: Hevo ingests new and updated records for the `contacts` and `deals` objects, using the `updated_at` field.
- **Full Load Data**: Hevo replicates the `activities` and `users` objects using Full Load.

### Deleted Records

When a record is deleted from the `contacts` or `deals` object in Orbitly CRM, Hevo does not remove the row from the Destination. The row is flagged as deleted.
<!-- ENG-QUESTION: What is the final name of the column that flags deleted rows? -->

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
- The Orbitly API does not return an `updated_at` value for activities. As a result, Hevo replicates the `activities` object using Full Load.

## Limitations

- Hevo does not flag deleted records for the `activities` and `users` objects.

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| TBC | NA | New document. |
