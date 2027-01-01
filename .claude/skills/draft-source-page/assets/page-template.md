# {{display_name}}

You can use Hevo Pipelines to replicate data from your {{display_name}} account to the Destination database or data warehouse.

<!-- IF more than one auth method. Otherwise, name the single method in one sentence. -->
You can authenticate your {{display_name}} account with Hevo using {{auth_methods}}.
<!-- END IF -->

<!-- IF the inputs give a release stage other than GA. -->
**Note**: {{display_name}} is available as {{release stage, copied from the inputs}}.
<!-- END IF -->

## Prerequisites

- An active {{display_name}} account from which data is to be ingested exists.
- {{one bullet per plan, role, or credential requirement in the inputs, with the auth method it applies to}}
- {{any additional prerequisite for the release stage, such as enabling a feature; only if the inputs give it}}
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

<!-- IF api_key is an auth method AND the notes give the location. -->
## Creating an API Key

**Note**: {{who can perform these steps}}

Perform the following steps to create an API key:

1. Log in to your {{display_name}} account.
2. {{navigation path, copied from the notes}}
3. {{create and copy the key; state any show-once warning before the reader leaves the page}}
<!-- END IF -->

## Configuring {{display_name}} as a Source

Perform the following steps to configure {{display_name}} as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select {{display_name}}.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. {{authenticate; one sub-bullet per auth method}}
6. On the **Configure your {{display_name}} Source** page, specify the following:
   - **Pipeline Name**: A unique name for the Pipeline.
   - **Historical Sync Duration**: {{only if historical_sync is in the configuration}}
7. Click **Test & Continue**.
8. Proceed to configuring the data ingestion and setting up the Destination.

## Data Replication

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| {{sync.default_frequency_minutes}} minutes | {{sync.min_frequency_minutes}} minutes |

- **Historical Data**: {{only if historical_sync is in the configuration}}
- **Incremental Data**: {{objects with replication: incremental, and the cursor field}}
- **Full Load Data**: {{objects with replication: full_load; give a reason only if the notes state it for that object}}

<!-- IF deletes is in the configuration. -->
### Deleted Records

{{what happens to deleted rows, and for which objects}}
<!-- END IF -->

## Data Model

The following is the list of tables (objects) that are created at the Destination when you run the Pipeline:

| Object | Mode | Primary Key | Cursor Field |
| --- | --- | --- | --- |
| `{{name}}` | {{Incremental or Full Load}} | `{{primary_key}}` | `{{cursor_field}}`, or - for Full Load |

## Source Considerations

- {{rate limit and what Hevo does when it is reached, if rate_limit is in the configuration}}
- {{other Source behavior that the inputs state}}

## Limitations

- {{what the inputs show is not supported}}

## Revision History

Refer to the following table for the list of key updates made to this page:

| Date | Release | Description of Change |
| --- | --- | --- |
| {{Mon-DD-YYYY}} | NA | New document. |
