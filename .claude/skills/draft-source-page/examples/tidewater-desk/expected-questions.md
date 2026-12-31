# Questions for engineering: Tidewater Desk

1. **What is the API rate limit, and what does Hevo do when it is reached?** `rate_limit` is missing from the configuration. Source Considerations is empty until this is answered. **Blocks publishing: Yes**
2. **What is the name of the column that flags deleted rows?** `deletes.method` is `soft_delete_flag`, but no column is named. Without it, readers cannot filter deleted rows. **Blocks publishing: Yes**
3. **Can the historical sync duration be changed after the Pipeline is created?** `historical_sync.configurable` is `true`, but it does not say when. The answer decides whether the step needs a warning. **Blocks publishing: Yes**
4. **What is the label of the API key field on the Configure page?** The inputs do not name it, so the step describes the value instead. **Blocks publishing: Yes**
