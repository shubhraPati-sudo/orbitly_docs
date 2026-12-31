# Questions for engineering: Orbitly CRM

All references are to `inputs/orbitly_crm.yaml`. No engineering notes or previous configuration were available.

1. **Where in Orbitly CRM does a user create an API key, who can create it, and is it shown only once?** `auth.api_key` gives only the header and the plan. The page has no "Creating an API Key" section, so a reader without a key cannot finish the setup. **Blocks publishing: Yes**
2. **What are the screens, field labels, and buttons for each authentication method?** `auth.methods` lists `oauth2` and `api_key`, but not how the user chooses or completes either one in Hevo. Step 5 describes the actions without naming UI elements. **Blocks publishing: Yes**
3. **Which Orbitly CRM role or permission does a user need to authorize Hevo using OAuth?** `auth.oauth2` lists only scopes. If a specific role is needed, it is missing from Prerequisites. **Blocks publishing: Yes**
4. **Is Enterprise an Orbitly CRM plan or a Hevo plan?** `auth.api_key.requires_plan` is `Enterprise`, but it does not say whose plan. Prerequisites mentions the plan without naming the product. **Blocks publishing: Yes**
5. **Does the historical sync duration also limit the Full Load objects?** `historical_sync.default_days` is 365, while `activities` and `users` are `full_load`. The page says that the first run uses the selected duration, and also that every run ingests all the data in these two objects. One statement may need an exception. **Blocks publishing: Yes**
6. **Do the ingestion frequencies apply to all teams, and what are the maximum frequency and the custom range?** `sync` has a default of 60 minutes and a minimum of 30 minutes. Hevo's shared frequency page gives a default of 6 hours for teams created after Release 2.21, so the default in the table could be wrong for those teams. **Blocks publishing: Yes**
7. **What is the name of the column that flags deleted rows, and what value does it contain?** `deletes.method` is `soft_delete_flag`, but no column is named. Without it, readers cannot filter deleted rows. **Blocks publishing: Yes**
8. **Which historical sync durations can the user select, and can the value be changed after the Pipeline is created?** `historical_sync.configurable` is `true`, with no options or timing. The answer decides whether step 6 needs a list or a warning. **Blocks publishing: Yes**
9. **What does the rate limit apply to: an account, a user, or an API key?** `rate_limit.requests_per_minute` is 100, with no scope. The answer would tell readers whether other integrations share the limit. **Blocks publishing: No**
10. **What happens in the Destination when an `activities` or `users` record is deleted?** `deletes.supported_objects` lists only `contacts` and `deals`. Limitations says that deletes are not flagged for the other two objects, but not whether their rows remain. **Blocks publishing: No**

The revision date is also `TBC`. The writer sets it at publication; it is not a question for engineering.
