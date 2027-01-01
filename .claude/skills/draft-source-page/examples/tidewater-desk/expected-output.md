# Tidewater Desk

You can use Hevo Pipelines to replicate data from your Tidewater Desk account to the Destination database or data warehouse.

You can authenticate your Tidewater Desk account with Hevo using an API key.

## Prerequisites

- An active Tidewater Desk account from which data is to be ingested exists.
- An API key is available to authenticate Hevo on your Tidewater Desk account.
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

<!-- ENG-QUESTION Q5: Is this connector GA, in beta, or in Early Access? Does it need any additional prerequisites? -->

## Creating an API Key

**Note**: Any Tidewater Desk user can perform these steps. The API key inherits the permissions of the user who creates it.

Perform the following steps to create an API key:

1. Log in to your Tidewater Desk account.
2. Go to **Profile** > **Access Keys**.
3. Create an API key, copy it, and save it in a secure location like any other password.

## Configuring Tidewater Desk as a Source

Perform the following steps to configure Tidewater Desk as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Tidewater Desk.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. On the **Configure your Tidewater Desk Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
   - The API key that you created.
     <!-- ENG-QUESTION Q4: What is the label of this field? -->
   - **Historical Sync Duration**: The duration for which you want to ingest existing data from the Source. Default duration: 90 days.
     <!-- ENG-QUESTION Q3: Can this value be changed after the Pipeline is created? -->
6. Click **Test & Continue**.
7. Proceed to configuring the data ingestion and setting up the Destination.

<!-- ENG-QUESTION Q6: Are these standard Hevo steps, page names, and buttons correct for this connector? -->

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| 180 minutes | 45 minutes |

- **Historical Data**: The first run of the Pipeline ingests historical data for the selected historical sync duration and loads it to the Destination.
- **Incremental Data**: Once the historical load is complete, Hevo ingests new and updated records for the `requests` object, using the `modified_at` field.
- **Full Load Data**: Hevo ingests all the data in the `agents` object in every run of the Pipeline.

### Deleted Records

When you delete a record from the `requests` object in Tidewater Desk, Hevo retains the row in the Destination and flags it as deleted.
<!-- ENG-QUESTION Q2: What is the name of the column that flags deleted rows? -->

## Data Model

The following is the list of tables (objects) that are created at the Destination when you run the Pipeline:

| Object | Mode | Primary Key | Cursor Field |
| --- | --- | --- | --- |
| `requests` | Incremental | `request_id` | `modified_at` |
| `agents` | Full Load | `agent_id` | - |

## Source Considerations

<!-- ENG-QUESTION Q1: rate_limit is missing. What is the limit, and what does Hevo do when it is reached? -->

## Limitations

- Hevo does not flag deleted records for the `agents` object.

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| TBC | NA | New document. |
