# Orbitly CRM

You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse.

You can authenticate your Orbitly CRM account with Hevo using OAuth or an API key.

## Prerequisites

- An active Orbitly CRM account from which data is to be ingested exists.
- If you authenticate using OAuth, the user who authorizes Hevo is an Orbitly account admin.
- If you authenticate using an API key, your Orbitly CRM account is on the Enterprise plan, and an [API key](#creating-an-api-key) is available.
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

## Creating an API Key

**Note**: Only an Orbitly account admin can perform these steps. Skip this section if you authenticate using OAuth.

Perform the following steps to create an API key:

1. Log in to your Orbitly CRM account.
2. Go to **Admin** > **Integrations** > **API Keys**.
3. Create an API key. The key is shown only once, so copy it before you leave the page, and save it in a secure location like any other password.

## Configuring Orbitly CRM as a Source

Perform the following steps to configure Orbitly CRM as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Orbitly CRM.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. Authenticate your Orbitly CRM account using one of the following methods:
   - **OAuth**: Log in to Orbitly CRM as an account admin, and authorize Hevo to access your data. Hevo requests the `crm.objects.read` and `crm.schemas.read` scopes.
     <!-- ENG-QUESTION: What are the exact screens and button labels in the OAuth flow, and where does the user choose between OAuth and an API key? -->
   - **API key**: Provide the API key that you created.
     <!-- ENG-QUESTION: What is the label of the API key field, and on which page does it appear? -->
6. On the **Configure your Orbitly CRM Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
   - **Historical Sync Duration**: The duration for which you want to ingest existing data from the Source. Default duration: 365 days.
     <!-- ENG-QUESTION: Which durations can the user select, and can the value be changed after the Pipeline is created? -->
7. Click **Test & Continue**.
8. Proceed to configuring the data ingestion and setting up the Destination.

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| 60 minutes | 30 minutes |

<!-- ENG-QUESTION: Does the default of 60 minutes apply to all teams, regardless of when the team was created? -->

- **Historical Data**: The first run of the Pipeline ingests historical data for the selected historical sync duration and loads it to the Destination.
  <!-- ENG-QUESTION: Does the historical sync duration also limit the Full Load objects, activities and users? -->
- **Incremental Data**: Once the historical load is complete, Hevo ingests new and updated records for the `contacts` and `deals` objects, using the `updated_at` field.
- **Full Load Data**: Hevo ingests all the data in the `activities` and `users` objects in every run of the Pipeline. Hevo uses Full Load for `activities` because the Orbitly API does not return an `updated_at` value for this object.

### Deleted Records

When you delete a record from the `contacts` or `deals` object in Orbitly CRM, Hevo retains the row in the Destination and flags it as deleted.
<!-- ENG-QUESTION: What is the final name of the column that flags deleted rows, and what value does it hold for a deleted row? -->

## Data Model

The following is the list of tables (objects) that are created at the Destination when you run the Pipeline:

| Object | Mode | Primary Key | Cursor Field |
| --- | --- | --- | --- |
| `contacts` | Incremental | `id` | `updated_at` |
| `deals` | Incremental | `id` | `updated_at` |
| `activities` | Full Load | `id` | - |
| `users` | Full Load | `id` | - |

## Source Considerations

- Orbitly CRM allows 100 API requests per minute. When this limit is reached, Hevo pauses and then retries the requests.

## Limitations

- Hevo does not flag deleted records for the `activities` and `users` objects.

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| TBC | NA | New document. |
