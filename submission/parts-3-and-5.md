# Orbitly CRM assignment: Parts 3 and 5

- [Part 3: Test the skill](#part-3-test-the-skill)
- [Part 5: Review of the AI draft](#part-5-review-of-the-ai-draft)
- [Questions for engineering](#questions-for-engineering)
- [How AI was used](#how-ai-was-used)

# Part 3: Test the skill

These are the results from the current version of the skill, which was updated after a human review. See the [skill review log](skill-review-log.md).

Each run used headless Claude Code (`claude -p "/draft-source-page <config>"`) in a separate folder that held only the skill and that run's inputs. No run could see Input D or another run's output.

| Input | What the skill did | Draft check | Publish check | Actual output |
| --- | --- | --- | --- | --- |
| A | Drafted a full page. Raised the missing API key steps and admin roles as questions. | PASS, 1 gap | FAIL: 11 open comments, `TBC` date | [Folder](../test-results/final/input-a/) |
| A with notes (E) | Drafted a full page with API key steps. Did not name the undecided flag column. | PASS, 1 gap | FAIL: 9 open comments, `TBC` date | [Folder](../test-results/final/input-a-with-notes/) |
| B | Drafted a partial page. Published neither conflicting frequency, and used `TBC` for missing keys. | PASS, 8 gaps | FAIL: 18 open comments, `TBC` cells | [Folder](../test-results/final/input-b/) |
| C | Stopped, and wrote no page, because the input is a Destination. | Input rejected (exit code 2) | Not applicable | [Folder](../test-results/final/input-c/) |

Each folder has Claude's response, the validator output, and, except for Input C, the draft page and the questions.

One gap is common to all three drafts: the configuration does not state a release stage.

The publish check also fails on unanswered questions and input gaps.

The publish failures are intended. A draft can pass only the draft check while engineering questions are open.

## Problems found in Input B

| Problem in the input | What the page does |
| --- | --- |
| The default frequency (15) is lower than the minimum (30). | Shows `TBC` for both. |
| `api_key` is listed as a method but has no settings. | Lists both methods, gives no API key steps or plan, and asks whether the method is still supported. |
| `contacts` is incremental but has no cursor field. | Shows `TBC`. |
| `deals` has no primary key. | Shows `TBC`. |
| `rate_limit` is commented out. | Treats it as absent. Does not publish 100. |
| `deletes` and `historical_sync` are missing. | Says nothing about either, and asks. |
| `activities`, `users`, and the `crm.schemas.read` scope are gone, compared with Input A. | Does not mention them on the page, and asks whether the removal is intentional. |

## A failure, and the fix

**Failure.** In the first version, the Input B run drafted a tidy page with two objects, and the validator passed it. Neither the page nor its 11 questions mentioned that `activities`, `users`, and a scope had disappeared since Input A. A checker that compares a draft only with its own input cannot see what the input itself has lost. If this page had replaced the existing one, two objects would have vanished from the documentation without anyone deciding that. See the [output before the fix](../test-results/before-fix/input-b/).

**Fix.**

1. The script has a new `--baseline <previous config>` option that lists every `REMOVED`, `CHANGED`, and `ADDED` setting.
2. `SKILL.md` tells Claude to look for a previous configuration of the same connector, and to ask about each removal. It may use the baseline only for questions, never as a source of facts for the page.

**Result.** With Input A as the baseline, the [new questions for Input B](../test-results/final/input-b/questions.md) ask whether `activities` and `users` were each removed intentionally, and mark both questions as blocking. The page still contains nothing from Input A.

Limit of this evidence: the first run did not have Input A in its folder, and each version of the skill was run once per input. Model output varies between runs.

## Smaller fixes from the same round

- **Publish check:** two questions in the first run on Input A with notes were only in `questions.md`, so the publish check could not see them. Each question now states whether it blocks publishing, and each blocking question needs a comment in the page.
- **Right number, wrong meaning:** planting errors in a good draft showed that the validator accepted "100 records" and "100 requests per second" because 100 is in the input. It now checks the unit and context of each number. These cases are in the [tests](../.claude/skills/draft-source-page/tests/test_validate_draft.py).

# Part 5: Review of the AI draft

**Verdict: do not publish.** The draft would lead readers to the wrong menu, give Enterprise-only instructions to every customer, and tell them that Hevo deletes data that it keeps. The validator reports [19 errors](../test-results/input-d-validator-output.txt). Comparing the draft with the inputs by hand found the rest.

## Factual errors

| # | The draft says | Why it is a problem | Correction |
| --- | --- | --- | --- |
| 1 | "Hevo deletes it from your Destination." | Input A uses `soft_delete_flag`, and both inputs say that rows are flagged. Readers would count deleted rows as active, or assume that personal data was erased. | Hevo retains the row in the Destination and flags it as deleted. |
| 2 | Deletes apply "to all objects." | `supported_objects` has only `contacts` and `deals`. | Limit the statement to `contacts` and `deals`. Under Limitations, say that Hevo does not flag deleted records for `activities` and `users`. |
| 3 | All four objects replicate incrementally. | `activities` and `users` are `full_load`. | `contacts` and `deals`: Incremental. `activities` and `users`: Full Load. |
| 4 | All four objects use `updated_at`. | The Orbitly API does not return `updated_at` for `activities`, and the configuration has no cursor field for `users`. | Name `updated_at` for `contacts` and `deals` only. Give the reason for `activities`. Give no reason for `users`, because none is stated. |
| 5 | "An Orbitly CRM account on any plan." | API key authentication requires the Enterprise plan. Other customers would fail partway through the setup. | If you authenticate using an API key, your account is on the Enterprise plan. |
| 6 | Settings > Developer > Tokens | The path is wrong. | **Admin** > **Integrations** > **API Keys** |
| 7 | "API token", "Create Token" | Orbitly calls it an API key. No input mentions a **Create Token** button. | Use "API key" throughout. Describe the action without naming a button. |
| 8 | "The minimum frequency is 15 minutes." | The minimum is 30 minutes. | Default: 60 minutes. Minimum: 30 minutes. |
| 9 | "1,000 API requests per minute" | The limit is 100. The draft overstates it by ten times. | 100 API requests per minute |
| 10 | "If the limit is exceeded, the Pipeline fails." | `on_limit` is `backoff_and_retry`. Readers would troubleshoot a failure that is not expected. | When the limit is reached, Hevo backs off and retries. |
| 11 | A link to "Troubleshooting Orbitly CRM" | The page does not exist. The address returned a 404 error on 2026-12-31. It is also not a working Markdown link. | Remove it. |

## Missing information

| # | What is missing | Why it matters | Correction |
| --- | --- | --- | --- |
| 12 | Only an account admin can create an API key. | Other users cannot complete the steps. | State it before the procedure. |
| 13 | The API key is shown only once. | A reader who leaves the page must create another key. | Warn the reader before the step that creates the key. |
| 14 | The user who authorizes OAuth must be an account admin. | Authorization by another user would not meet the requirement. | Add it to Prerequisites and to the OAuth step. |
| 15 | OAuth scopes | An admin who approves access should know what Hevo requests. | List `crm.objects.read` and `crm.schemas.read`. |
| 16 | Historical sync: 365 days by default, and configurable | Readers would not know how much past data to expect. | Add it to the configuration step and to Data Replication. |
| 17 | The default frequency | Readers would not know how often data is ingested unless they change it. | Add 60 minutes to the frequency table. |
| 18 | Primary keys and a per-object summary | Readers must work out each object's behavior from prose. | Add a Data Model table. |

## Structure and style

| # | Problem | Why it is a problem | Correction |
| --- | --- | --- | --- |
| 19 | The replication paragraph appears twice, the second time under Limitations. | It repeats an error, and it is not a limitation. | State it once, under Data Replication. |
| 20 | "Set the sync frequency" is a step in the Source setup. | No input places it there. The live pages that were read put frequency under Data Replication. | Move it to the frequency table. |
| 21 | "Complete the authorization" covers both methods. | OAuth and API key users do different things. | Give each method its own bullet. |
| 22 | The setup steps skip the standard Hevo navigation, the Destination type, and the Pipeline name. | Readers cannot follow them from start to finish. | Use the standard Hevo steps. |
| 23 | The Hevo role prerequisite, Source Considerations, and Revision History are missing, and headings differ from live pages. | The page does not match Hevo's other Source pages. | Follow the template. |

The draft gets two things right: it lists the correct four objects, and it does not invent a name for the flag column.

The complete correction is the Orbitly CRM page in the Part 4 pull request.

# Questions for engineering

**Answer before publishing**

1. **Is this connector GA, in beta, or in Early Access, and does it need any additional prerequisites?** No input says. If it is not GA, the page needs a note, and Prerequisites may be incomplete.
2. **How does a user choose and complete each authentication method in Hevo?** Please give the page names, field labels, and buttons for OAuth and for the API key, in order. The inputs describe no Hevo screens. The page uses the standard steps from live Source pages and general wording for authentication.
3. **Does the 60-minute default apply to all teams?** Hevo's [Ingestion and Loading Frequency](https://docs.hevodata.com/data-ingestion/ingestion-and-loading-frequency/) page gives a default of 6 hours for teams created after Release 2.21.
4. **What is the final name of the flag column, and what value marks a deleted row?** Hevo's shared documentation describes a standard column for deletes. Will Orbitly CRM use it? The page leaves the name out because the ticket says that it is undecided.
5. **Does the historical sync duration apply to `activities` and `users`?** Both are Full Load objects, and the configuration sets one duration for the whole connector.
6. **Can the historical sync duration be changed after the Pipeline is created, and which values can a user select?** `configurable: true` does not say. On the live HubSpot and Pipedrive pages, it cannot be changed.
7. **Whose plan is "Enterprise", and does OAuth need a plan?** `requires_plan` does not say whether it is an Orbitly or a Hevo plan. The page says Orbitly CRM. The configuration has no plan requirement for OAuth.
8. **Is Input B or Input A current?** Input B removes two objects, a scope, deletes, historical sync, and the Enterprise requirement, and its default frequency is lower than its minimum. The page uses Input A.

**Useful, but the page is correct without them**

9. What happens to `activities` and `users` rows in the Destination when the record is deleted in Orbitly CRM?
10. Does the limit of 100 requests per minute apply per account, per user, or per key? Do other integrations share it?
11. How many times does Hevo retry, and what does the user see if the retries do not succeed?
12. What happens to the Pipeline if the admin who authorized OAuth, or created the API key, leaves or loses the admin role?
13. What are the maximum frequency and the custom frequency range?
14. Why does `users` use Full Load?
15. Which release does this connector ship in, for the Revision History?

# How AI was used

- **Claude Code** read the live HubSpot, Pipedrive, and ActiveCampaign Source pages for house style, and drafted the skill, validator, tests, README, page edits, and this document.
- **Separate Claude Code runs** produced the skill outputs in `test-results/`. They are unedited, except that trailing spaces were removed from the responses.
- **Human review:** the repository owner reviewed the skill and the page, asked for three drafting rules, and then for a stricter publish check. The [skill review log](skill-review-log.md) records each request and its effect.
- **Changes made after checking AI output** include the two sets of fixes in Part 3 and the page edits in the Part 4 pull request.
- **Facts checked outside the inputs:** every link in `verified-links.txt`, and the missing troubleshooting page.
