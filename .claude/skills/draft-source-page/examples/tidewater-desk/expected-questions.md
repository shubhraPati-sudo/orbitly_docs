# Questions for engineering: Tidewater Desk

## Questions

1. **What is the API rate limit, and what does Hevo do when it is reached?** `rate_limit` is missing from the configuration. Source Considerations is empty until this is answered. **Blocks publishing: Yes**
2. **What is the name of the column that flags deleted rows?** `deletes.method` is `soft_delete_flag`, but no column is named. Without it, readers cannot filter deleted rows. **Blocks publishing: Yes**
3. **Can the historical sync duration be changed after the Pipeline is created?** `historical_sync.configurable` is `true`, but it does not say when. The answer decides whether the step needs a warning. **Blocks publishing: Yes**
4. **What is the label of the API key field on the Configure page?** The inputs do not name it, so the step describes the value instead. **Blocks publishing: Yes**
5. **Is this connector GA, in beta, or in Early Access, and does it need any additional prerequisites?** Neither input gives a release stage. The page makes no statement about it. If the connector is not GA, the page needs a note, and Prerequisites may be incomplete. **Blocks publishing: Yes**
6. **Are the standard Hevo steps correct for this connector?** They come from the template. See "Statements to confirm". **Blocks publishing: Yes**

## Status

| ID | Question | Blocks publishing | Status | Answer and source |
| --- | --- | --- | --- | --- |
| Q1 | API rate limit, and behavior at the limit | Yes | Open | - |
| Q2 | Name of the column that flags deleted rows | Yes | Open | - |
| Q3 | Whether the historical sync duration can be changed later | Yes | Open | - |
| Q4 | Label of the API key field | Yes | Open | - |
| Q5 | Release stage, and additional prerequisites | Yes | Open | - |
| Q6 | Whether the standard Hevo steps are correct | Yes | Open | - |

## Discrepancies

None found.

## Statements to confirm

| Statement on the page | Why it needs confirmation |
| --- | --- |
| The page names and buttons in "Configuring Tidewater Desk as a Source", such as **Test & Continue** | Standard Hevo text from the template. The inputs describe no Hevo screens. |
| The Hevo roles in Prerequisites | Standard Hevo text from the template. |
| "Hevo ingests all the data in the `agents` object in every run of the Pipeline." | Interpretation of `replication: full_load`. |
| "Hevo does not flag deleted records for the `agents` object." | Interpretation: `agents` is not in `deletes.supported_objects`. |
