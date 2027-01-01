# Orbitly CRM

You can use Hevo Pipelines to replicate data from your Orbitly CRM account to the Destination database or data warehouse.

You can authenticate your Orbitly CRM account with Hevo using OAuth or an API key.

## Prerequisites

- An active Orbitly CRM account from which data is to be ingested exists.
- If you authenticate using OAuth, the user who authorizes Hevo is an Orbitly account admin.
- If you authenticate using an API key, your Orbitly CRM account is on the Enterprise plan, and an [API key](#creating-an-api-key) is available.
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

<!-- ENG-QUESTION Q1: Is this connector GA, in beta, or in Early Access? Does it need any additional prerequisites, such as an Orbitly plan for OAuth? -->

## Creating an API Key

**Note**: Only an Orbitly account admin can perform these steps.

Perform the following steps to create an API key:

1. Log in to your Orbitly CRM account.
2. Go to **Admin** > **Integrations** > **API Keys**.
3. Create an API key. The key is shown only once, when it is created. Copy it and save it in a secure location like any other password.
   <!-- ENG-QUESTION Q8: What are the labels of the buttons and fields for creating and copying the key? -->

## Configuring Orbitly CRM as a Source

Perform the following steps to configure Orbitly CRM as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Orbitly CRM.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. Authenticate Hevo on your Orbitly CRM account using one of the following methods:
   - OAuth: Authorize Hevo to access your Orbitly CRM account. Hevo uses the `crm.objects.read` and `crm.schemas.read` scopes.
   - API key: Provide the API key that you created.
     <!-- ENG-QUESTION Q3: What are the page names, buttons, and field labels for each authentication method? -->
6. On the **Configure your Orbitly CRM Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
   - **Historical Sync Duration**: The duration for which you want to ingest historical data. Default duration: 365 days.
     <!-- ENG-QUESTION Q5: What values are allowed, can the duration be changed after the Pipeline is created, and which objects does it apply to? -->
7. Click **Test & Continue**.
8. Proceed to configuring the data ingestion and setting up the Destination.

<!-- ENG-QUESTION Q6: Are these standard Hevo steps, page names, and buttons correct for this connector? -->

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| 60 minutes | 30 minutes |

<!-- ENG-QUESTION Q4: Does the default of 60 minutes apply to all teams? The shared Hevo page gives a different default for newer teams. -->

- **Historical Data**: Hevo ingests historical data for the historical sync duration that you specify while configuring the Source.
- **Incremental Data**: Hevo ingests new and updated records for the `contacts` and `deals` objects, using the `updated_at` field.
- **Full Load Data**: Hevo ingests all the data in the `activities` and `users` objects in every run of the Pipeline. Hevo uses Full Load for the `activities` object because the Orbitly API does not return an `updated_at` value for it.
  <!-- ENG-QUESTION Q9: Why does the users object use Full Load? -->

### Deleted Records

Deleted rows for the `contacts` and `deals` objects stay in the Destination and are flagged as deleted.
<!-- ENG-QUESTION Q2: What is the final name of the column that flags deleted rows? -->

## Data Model

The following is the list of tables (objects) that are created at the Destination when you run the Pipeline:

| Object | Mode | Primary Key | Cursor Field |
| --- | --- | --- | --- |
| `contacts` | Incremental | `id` | `updated_at` |
| `deals` | Incremental | `id` | `updated_at` |
| `activities` | Full Load | `id` | - |
| `users` | Full Load | `id` | - |

## Source Considerations

- The rate limit is 100 requests per minute. When this limit is reached, Hevo backs off and retries.
  <!-- ENG-QUESTION Q7: Who sets this limit, and does it apply per account, per user, or per API key? -->

## Limitations

- Hevo does not flag deleted records for the `activities` and `users` objects.

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| TBC | NA | New document. |
