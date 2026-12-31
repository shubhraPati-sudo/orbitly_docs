# Notes from the Orbitly CRM engineering ticket

- Only an Orbitly account admin can create an API key. In Orbitly, API keys are created under Admin > Integrations > API Keys. The key is shown only once, when it is created.
- For OAuth, the user who authorizes Hevo must be an Orbitly account admin.
- activities uses full load because the Orbitly API does not return an updated_at value for activities.
- Deleted rows for contacts and deals are flagged in the Destination. The name of the flag column is still being finalized.
