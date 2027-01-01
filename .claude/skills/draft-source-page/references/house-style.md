# House style for Hevo Source pages

Derived from these live pages, read on 2026-12-31:

- [HubSpot](https://docs.hevodata.com/sources/mkt-analytics/hubspot/): OAuth Source
- [Pipedrive](https://docs.hevodata.com/sources/mkt-analytics/pipedrive/): CRM Source with a Mode column in the data model
- [ActiveCampaign](https://docs.hevodata.com/sources/mkt-analytics/activecampaign/): API key Source

These pages are for style only. **Never copy a fact from another connector's page.**

## Structure

- Section order: introduction, Prerequisites, an optional "Creating ..." or "Obtaining ..." credentials section, "Configuring X as a Source", Data Replication, Data Model, Source Considerations, Limitations, Revision History.
- Introduce each procedure with "Perform the following steps to ...:".
- Data Replication opens with a frequency table, followed by **Historical Data** and **Incremental Data** bullets.
- Revision History is a table: Date (`Mon-DD-YYYY`) | Release | Description of Change. Use `NA` if there is no release number.

## Language

- Capitalize Hevo terms: Source, Destination, Pipeline, Full Load, Incremental, Event.
- Use second person, present tense, and active voice. One action per step.
- State a condition or consequence before the action that it affects.
- Bold UI labels exactly as they appear. Do not bold for emphasis, except for the lead-in term of a bullet and **Note**.
- Use code formatting for object names, fields, and scopes.
- Write **Note**: on its own line, directly under the step or paragraph it qualifies.
- Say each fact once. Link to a shared page rather than repeat it.

## Deliberate differences from the live pages

- The frequency table has only the values in the configuration. Live pages also list a maximum, a custom range, and values by team creation date. Ask for these; do not copy them. The shared [Ingestion and Loading Frequency](https://docs.hevodata.com/data-ingestion/ingestion-and-loading-frequency/) page gives a default of 6 hours for teams created after Release 2.21, so also ask whether the configured default applies to all teams.
- Live pages state that the Pipeline name can have up to 255 characters. No connector configuration contains this value, so leave it out.
- Live pages link to the Source vendor's site. This skill allows links to docs.hevodata.com only.
