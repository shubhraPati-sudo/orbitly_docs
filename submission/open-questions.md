# Open questions: Orbitly CRM page

This file summarizes the questions that engineering must answer. **Each one is also a hidden `ENG-QUESTION` comment in the page, so the publish check fails until all of them are resolved.** When a question is answered, update the page, and remove both the comment and the entry here.

| # | Question for engineering | Section affected | What the page says now |
| --- | --- | --- | --- |
| 1 | Is the connector GA, in beta, or in Early Access? Does it need any additional prerequisites? | Prerequisites | Nothing about the release stage |
| 2 | What are the page names, field labels, and buttons for each authentication method? | Configuring Orbitly CRM as a Source, step 5 | Describes the action without naming a screen |
| 3 | Are the standard Hevo steps, page names, and buttons correct for this connector? | Configuring Orbitly CRM as a Source | Uses the standard steps from live Source pages |
| 4 | Does the 60-minute default apply to all teams? **Discrepancy:** Hevo's shared documentation says 6 hours for teams created after Release 2.21. | Data Replication, FAQs | 60 minutes, as in the configuration |
| 5 | What is the final name of the column that flags deleted rows? | Deleted Records, FAQs | Says that rows are flagged, and does not name the column |
| 6 | Does the historical sync duration apply to `activities` and `users`, which use Full Load? | Data Replication, FAQs | States the duration without listing objects |
| 7 | Which historical sync durations can a user select? Can the value be changed after the Pipeline is created? | Configuring Orbitly CRM as a Source, step 6 | States the default, and that the user can specify the value |
| 8 | Is "Enterprise" an Orbitly plan? Does OAuth need a plan? | Prerequisites, FAQs | Calls it the Orbitly CRM Enterprise plan, and gives no plan for OAuth |

## Statements in the FAQs to confirm

Each statement has a comment in the page.

| Statement | Why it needs confirmation |
| --- | --- |
| A user who did not save the API key needs a new one. | Interpretation. The ticket says only that the key is shown once. |
| If the admin's access changes, reauthorize the account. | From Hevo's shared page on reauthorizing OAuth accounts, not from the Orbitly CRM inputs. |
| Flagged rows do not indicate a replication error. | Interpretation of `soft_delete_flag`. |
| Creating an API key depends on the Enterprise plan. | The configuration says that API key *authentication* requires the plan. It does not say whether other plans can create a key. |
