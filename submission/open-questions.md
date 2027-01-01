# Open questions: Orbitly CRM page

These are the questions that engineering must answer before the Orbitly CRM page is published. Each one has a hidden comment in the page with the same ID.

The publish check reads the Status table. It fails until every question is marked `Answered`, with the answer and its source.

## Status

| ID | Question | Blocks publishing | Status | Answer and source |
| --- | --- | --- | --- | --- |
| Q1 | Is the connector GA, in beta, or in Early Access? Does it need any additional prerequisites? | Yes | Open | - |
| Q2 | What are the page names, field labels, and buttons for each authentication method? | Yes | Open | - |
| Q3 | Are the standard Hevo steps, page names, and buttons correct for this connector? | Yes | Open | - |
| Q4 | Does the 60-minute default apply to all teams? What are the maximum frequency and the custom range? | Yes | Open | - |
| Q5 | What is the final name of the column that flags deleted rows? | Yes | Open | - |
| Q6 | Does the historical sync duration apply to `activities` and `users`, which use Full Load? | Yes | Open | - |
| Q7 | Which historical sync durations can a user select? Can the value be changed after the Pipeline is created? | Yes | Open | - |
| Q8 | Is "Enterprise" an Orbitly plan? Does OAuth need a plan? | Yes | Open | - |
| Q9 | Should a user who did not save the API key create another one? | Yes | Open | - |
| Q10 | Does Hevo's standard OAuth reauthorization process apply to this connector? | Yes | Open | - |
| Q11 | Is it correct that flagged rows do not indicate a replication error? | Yes | Open | - |
| Q12 | Can an admin on a plan other than Enterprise create an API key? | Yes | Open | - |

## What the page says now

| ID | Section | Current text, and why it needs confirmation |
| --- | --- | --- |
| Q1 | Prerequisites | Says nothing about the release stage, because no input gives one. |
| Q2 | Configuration, step 5 | Describes the action without naming a screen. |
| Q3 | Configuration | Uses the standard steps from live Source pages. |
| Q4 | Data Replication, FAQs | Says 60 minutes, as in the configuration. **Discrepancy:** Hevo's shared documentation says 6 hours for teams created after Release 2.21. |
| Q5 | Deleted Records, FAQs | Says that rows are flagged, and does not name the column. |
| Q6 | Data Replication, FAQs | Gives the duration without listing objects. |
| Q7 | Configuration, step 6 | Gives the default, and says that the user can specify the value. |
| Q8 | Prerequisites, FAQs | Calls it the Orbitly CRM Enterprise plan, and gives no plan for OAuth. |
| Q9 | FAQs | Interpretation. The ticket says only that the key is shown once. |
| Q10 | FAQs | From a shared Hevo page, not from the Orbitly CRM inputs. |
| Q11 | FAQs | Interpretation of `soft_delete_flag`. |
| Q12 | FAQs | The configuration says only that API key authentication requires the Enterprise plan. |
