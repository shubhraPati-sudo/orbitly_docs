---
title: Orbitly CRM
description: Learn how to configure Orbitly CRM as a Source in Hevo, authenticate using OAuth or an API key, and replicate contacts, deals, activities, and users to your Destination.
keywords:
  - Orbitly CRM
  - Orbitly CRM Source
  - Orbitly CRM connector
  - Orbitly CRM integration
  - Orbitly CRM Hevo integration
  - connect Orbitly CRM to Hevo
  - Orbitly CRM data replication
  - Orbitly CRM data pipeline
  - Orbitly CRM to data warehouse
  - Orbitly CRM to database
  - Orbitly CRM API key
  - create Orbitly CRM API key
  - Orbitly CRM OAuth
  - Orbitly CRM contacts
  - Orbitly CRM deals
  - Orbitly CRM activities
  - Orbitly CRM users
  - Orbitly CRM historical data
  - Orbitly CRM ingestion frequency
  - Orbitly CRM incremental data
  - Orbitly CRM Full Load
  - Orbitly CRM deleted records
  - Orbitly CRM API rate limit
  - Hevo Pipelines
  - Hevo CRM Source
---

# Orbitly CRM

You can use Hevo Pipelines to replicate contacts, deals, activities, and users from your Orbitly CRM account to a [Destination](https://docs.hevodata.com/destinations/) database or data warehouse. You can authenticate your Orbitly CRM account with Hevo using OAuth or an API key.

The Orbitly CRM Source page explains how to create an API key, configure the Orbitly CRM Source, and understand how Hevo replicates Orbitly CRM data. For answers to common questions, read [Frequently Asked Questions](#frequently-asked-questions).

## Prerequisites

Ensure that the following requirements are met before you configure Orbitly CRM as a Source:

- You have an active Orbitly CRM account that contains the data you want to replicate.
- The requirement for your authentication method is met:
  - **OAuth**: The user who authorizes Hevo is an Orbitly account admin.
  - **API key**: Your Orbitly CRM account is on the Enterprise plan, and an Orbitly account admin has [created an API key](#creating-an-api-key).
- You are assigned the [Team Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator), [Team Collaborator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#collaborator), or [Pipeline Administrator](https://docs.hevodata.com/getting-started/creating-your-hevo-account/roles-workspace/#administrator) role in Hevo to create the Pipeline.

<!-- ENG-QUESTION Q1: Is this connector GA, in beta, or in Early Access? Does it need any additional prerequisites? -->
<!-- ENG-QUESTION Q8: Is "Enterprise" (auth.api_key.requires_plan) an Orbitly plan? Does OAuth have a plan requirement? -->

## Creating an API Key

Create an API key only if you want to use API key authentication. If you want to use OAuth, proceed to [Configuring Orbitly CRM as a Source](#configuring-orbitly-crm-as-a-source).

**Note**: Only an Orbitly account admin can create an API key. Orbitly CRM shows the API key only once, when the API key is created.

Perform the following steps to create an API key:

1. Log in to your Orbitly CRM account as an Orbitly account admin.
2. Go to **Admin** > **Integrations** > **API Keys**.
3. Create an API key.
4. Copy the API key, and save the API key for use in the Hevo Pipeline configuration.

## Configuring Orbitly CRM as a Source

Perform the following steps to configure Orbitly CRM as the Source in your Pipeline:

1. Click **PIPELINES** in the [Navigation Bar](https://docs.hevodata.com/getting-started/familiarizing-with-the-ui/navigation-bar/).
2. Click **+ Create Pipeline** in the [Pipelines List View](https://docs.hevodata.com/pipelines/familiarizing-with-the-pipelines-ui/#pipelines-list-view).
3. On the **Select Source Type** page, select Orbitly CRM.
4. On the **Select Destination Type** page, select the type of Destination you want to use.
5. Authenticate your Orbitly CRM account using one of the following methods:
   - **OAuth**: As an Orbitly account admin, authorize Hevo to access your Orbitly CRM account. The OAuth scopes are `crm.objects.read` and `crm.schemas.read`.
   - **API key**: Specify the API key that the Orbitly account admin created.
   <!-- ENG-QUESTION Q2: What are the page names, field labels, and buttons for selecting and completing each authentication method? -->
6. On the **Configure your Orbitly CRM Source** page, specify the following:
   - **Pipeline Name**: Enter a unique name for the Pipeline.
   - **Historical Sync Duration**: Specify the duration for which you want to ingest historical data from Orbitly CRM. The default duration is 365 days.
     <!-- ENG-QUESTION Q7: Which values can the user select? Can the value be changed after the Pipeline is created? -->
7. Click **Test & Continue**.
8. Configure the data ingestion settings, and set up the Destination.

<!-- ENG-QUESTION Q3: Are these standard Hevo steps, page names, and buttons correct for this connector? -->

## Data Replication

The following table lists the ingestion frequencies for the Orbitly CRM Source:

| Default Ingestion Frequency | Minimum Ingestion Frequency |
| --- | --- |
| 60 minutes | 30 minutes |

<!-- ENG-QUESTION Q4: Does the 60-minute default apply to all teams? The shared Hevo frequency page gives 6 hours for teams created after Release 2.21. What are the maximum frequency and the custom range? -->

Hevo replicates Orbitly CRM data in the following ways:

- **Historical Data**: Hevo ingests [historical data](https://docs.hevodata.com/data-ingestion/types-of-data-synchronization/#historical-data) for the historical sync duration that you specify while configuring the Source.
  <!-- ENG-QUESTION Q6: Does the historical sync duration also apply to the Full Load objects, activities and users? -->
- **Incremental Data**: Hevo ingests [new and updated records](https://docs.hevodata.com/data-ingestion/types-of-data-synchronization/#incremental-data) for the `contacts` and `deals` objects. Hevo uses the `updated_at` field to identify new and updated records.
- **Full Load Data**: Hevo replicates the `activities` and `users` objects using [Full Load](https://docs.hevodata.com/data-ingestion/ingestion-modes-and-query-modes/query-modes-for-ingesting-data/#full-load).

### Deleted Records

When a record is deleted from the `contacts` or `deals` object in Orbitly CRM, Hevo retains the corresponding row in the Destination and flags the row as deleted.

<!-- ENG-QUESTION Q5: What is the final name of the column that flags deleted rows? -->

## Data Model

The following table lists the Orbitly CRM objects that Hevo replicates. A hyphen (-) in the Cursor Field column indicates that the object does not have a cursor field.

| Object | Mode | Primary Key | Cursor Field |
| --- | --- | --- | --- |
| `contacts` | Incremental | `id` | `updated_at` |
| `deals` | Incremental | `id` | `updated_at` |
| `activities` | Full Load | `id` | - |
| `users` | Full Load | `id` | - |

## Source Considerations

- The API rate limit is 100 requests per minute. When the rate limit is reached, Hevo backs off and retries the requests.
- The Orbitly API does not return an `updated_at` value for activities. As a result, Hevo replicates the `activities` object using Full Load.

## Limitations

- Hevo does not flag deleted records for the `activities` and `users` objects.

## Frequently Asked Questions

Select a question to view the answer.

### Setup and Authentication

<details>
<summary><strong>Which authentication method can I use to connect Orbitly CRM to Hevo?</strong></summary>

You can use OAuth or an API key. API key authentication requires the Orbitly CRM Enterprise plan. Both methods require an Orbitly account admin: the admin either authorizes Hevo using OAuth or creates the API key.

</details>

<details>
<summary><strong>Why am I unable to create an Orbitly CRM API key?</strong></summary>

API key creation is restricted to Orbitly account admins. Ask an Orbitly account admin to complete the steps in [Creating an API Key](#creating-an-api-key).

</details>

<details>
<summary><strong>Can I view the Orbitly CRM API key again after creating the key?</strong></summary>

Orbitly CRM shows the API key only once, at the time of creation. Copy and save the API key during creation.

</details>

### Data Replication and Sync Frequency

<details>
<summary><strong>Which Orbitly CRM objects can I replicate using Hevo?</strong></summary>

You can replicate the `contacts`, `deals`, `activities`, and `users` objects. For the replication mode and primary key of each object, read [Data Model](#data-model).

</details>

<details>
<summary><strong>What is the default ingestion frequency for Orbitly CRM?</strong></summary>

Hevo ingests Orbitly CRM data every 60 minutes by default. To select a different ingestion frequency, read [Changing the Default Ingestion Frequency](https://docs.hevodata.com/pipelines/working-with-pipelines/scheduling-a-pipeline/#changing-the-default-ingestion-frequency).

</details>

<details>
<summary><strong>Can I set an ingestion frequency shorter than 30 minutes for Orbitly CRM?</strong></summary>

The shortest ingestion frequency that you can set for the Orbitly CRM Source is 30 minutes.

</details>

<details>
<summary><strong>How much historical data does Hevo ingest from Orbitly CRM?</strong></summary>

Hevo ingests 365 days of historical data by default. To ingest historical data for a different duration, specify the **Historical Sync Duration** while configuring the Source.

</details>

<details>
<summary><strong>Why does Hevo use Full Load for the activities object?</strong></summary>

Hevo uses the `updated_at` field to ingest `contacts` and `deals` incrementally. The Orbitly API does not return an `updated_at` value for activities, so Hevo uses Full Load for the `activities` object.

</details>

### Troubleshooting

<details>
<summary><strong>Why do deleted contacts and deals still appear in the Destination?</strong></summary>

Hevo retains deleted contacts and deals in the Destination, and flags the corresponding rows as deleted.

</details>

<details>
<summary><strong>Why are deleted activities and users not flagged in the Destination?</strong></summary>

Hevo supports flagging deleted records only for the `contacts` and `deals` objects. For more information, read [Limitations](#limitations).

</details>

<details>
<summary><strong>What happens when Hevo reaches the Orbitly CRM API rate limit?</strong></summary>

At the limit of 100 API requests per minute, Hevo backs off and retries the requests. To reduce the number of API requests, read [Best Practices to Avoid Reaching Source API Rate Limits](https://docs.hevodata.com/data-ingestion/best-practices-to-avoid-reaching-rate-limits-for-saas-sources/).

</details>

<details>
<summary><strong>Whom can I contact if I need help with the Orbitly CRM Source?</strong></summary>

Contact [Hevo Support](https://docs.hevodata.com/introduction/support/).

</details>

## Revision History

Refer to the following table for the list of key updates made to the Orbitly CRM page:

| Date | Release | Description of Change |
| --- | --- | --- |
| Jan-01-2027 | NA | New document. |
