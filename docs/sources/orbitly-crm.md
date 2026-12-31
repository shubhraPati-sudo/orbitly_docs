# Orbitly CRM

You can use Hevo Pipelines to replicate contacts, deals, activities, and users from your Orbitly CRM account to the Destination database or data warehouse.

You can authenticate your Orbitly CRM account with Hevo using OAuth or an API key.

## Prerequisites

- An active Orbitly CRM account from which data is to be ingested exists.
- The following requirement is met for your authentication method:
  - **OAuth**: The user who authorizes Hevo is an Orbitly account admin.
  - **API key**: Your Orbitly CRM account is on the Enterprise plan, and an Orbitly account admin has [created an API key](#creating-an-api-key).
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

## Creating an API Key

Skip this section if you authenticate using OAuth.

**Note**: Only an Orbitly account admin can create an API key. The key is shown only once, when it is created, so be ready to save it.

Perform the following steps to create an API key:

1. Log in to your Orbitly CRM account.
2. Go to **Admin** > **Integrations** > **API Keys**.
3. Create an API key.
4. Copy the API key before you leave the page, and save it in a secure location like any other password.

## Configuring Orbitly CRM as a Source

Perform the following steps to configure Orbitly CRM as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Orbitly CRM.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. Authenticate your Orbitly CRM account using one of the following methods:
   - **OAuth**: Log in to Orbitly CRM as an account admin, and authorize Hevo to access your data. Hevo uses the `crm.objects.read` and `crm.schemas.read` scopes.
   - **API key**: Enter the API key that you created.
6. On the **Configure your Orbitly CRM Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
   - **Historical Sync Duration**: The duration for which you want to ingest existing data from the Source. Default duration: 365 days.
7. Click **Test & Continue**.
8. Proceed to configuring the data ingestion and setting up the Destination.

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| 60 minutes | 30 minutes |

- **Historical Data**: The first run of the Pipeline ingests historical data on the basis of the historical sync duration that you specify, and loads it to the Destination.
- **Incremental Data**: Once the historical load is complete, Hevo ingests only new and updated records for the `contacts` and `deals` objects, as per the [ingestion frequency](https://docs.hevodata.com/data-ingestion/ingestion-and-loading-frequency/#ingestion-frequency). Hevo uses the `updated_at` field to identify these records.
- **Full Load Data**: Hevo ingests the `activities` and `users` objects in full in every run of the Pipeline, not only the new and updated records.

### Deleted Records

When you delete a record from the `contacts` or `deals` object in Orbitly CRM, Hevo does not remove the row from the Destination. Instead, it flags the row as deleted.

## Data Model

The following is the list of tables (objects) that are created at the Destination when you run the Pipeline:

| Object | Mode | Primary Key | Cursor Field |
| --- | --- | --- | --- |
| `contacts` | Incremental | `id` | `updated_at` |
| `deals` | Incremental | `id` | `updated_at` |
| `activities` | Full Load | `id` | - |
| `users` | Full Load | `id` | - |

## Source Considerations

- Orbitly CRM allows 100 API requests per minute. When this limit is reached, Hevo waits and then retries the requests.
- The Orbitly API does not return an `updated_at` value for activities. As a result, Hevo ingests the `activities` object in Full Load mode.

## Limitations

- Hevo does not flag deleted records for the `activities` and `users` objects. Read [Deleted Records](#deleted-records).

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| Dec-31-2026 | NA | New document. |
