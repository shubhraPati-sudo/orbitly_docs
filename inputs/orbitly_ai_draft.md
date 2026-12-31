# Orbitly CRM

Orbitly CRM is a customer relationship management platform. Use Hevo to replicate your Orbitly CRM data to your Destination.

## Prerequisites

- An Orbitly CRM account on any plan.
- An API token, if you use API key authentication.

## Generate an API token

1. Log in to Orbitly CRM.
2. Go to Settings > Developer > Tokens.
3. Click Create Token, and copy the token.

## Configure Orbitly CRM as a Source

1. In the Hevo UI, select Orbitly CRM as the Source.
2. Select OAuth or API Key authentication, and complete the authorization.
3. Set the sync frequency. The minimum frequency is 15 minutes.
4. Click Test & Continue.

## Data replication

Hevo replicates the contacts, deals, activities, and users objects incrementally, using the updated_at field.

## Deleted records

When you delete a record in Orbitly CRM, Hevo deletes it from your Destination. This applies to all objects.

## Limitations

- Orbitly CRM allows up to 1,000 API requests per minute. If the limit is exceeded, the Pipeline fails.

Hevo replicates the contacts, deals, activities, and users objects incrementally, using the updated_at field.

For help with errors, read Troubleshooting Orbitly CRM (docs.hevodata.com/sources/crm/orbitly-troubleshooting).
