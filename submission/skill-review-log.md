# Skill review log

This log records each human review of the `draft-source-page` skill: what the reviewer asked for, what changed in the skill, and what changed in its output. Add the newest review at the top.

## Review 1: 2027-01-01 (UTC)

| | |
| --- | --- |
| **Reviewer** | [shubhraPati-sudo](https://github.com/shubhraPati-sudo) |
| **Reviewed** | `SKILL.md` and the Orbitly CRM page, as first submitted in pull requests 1 and 2 |
| **Decision** | Update the skill, run it again, and revise the page from the new output |
| **Implemented by** | Claude Code, from the reviewer's instructions |

### What the reviewer asked for

The reviewer asked for these rules to apply to both the page and the list of questions. Quoted as written:

1. > Any vague phrasing, made up information or guesses flag it for confirmation
2. > Make sure the draft strictly aligns with the input, no deviation, if any discrepancy, flag it.
3. > Question if this is a GA/beta feature/ Early access feature or if required any specific additional prerequisites

### What changed in the skill

| Request | Change in `SKILL.md` | Change in the validator or other files |
| --- | --- | --- |
| 1. Flag vague phrasing, made-up information, and guesses | Added as a rule for the page and the questions. Vague words are not allowed. New "Statements to confirm" section in `questions.md` lists template text and interpretations, with reasons. The standard Hevo UI steps now always get a confirmation question. | New `vague` check fails a draft that uses words such as "may", "usually", or "several". |
| 2. Align strictly with the input, and flag discrepancies | New step 4: compare each sentence with the setting or note that supports it. Claude must not add a cause, a result, or a detail. If the inputs disagree, neither version is published. New "Discrepancies" section in `questions.md` quotes both versions. | None. The script already compares names, values, and modes. Whether a sentence says more than the input needs a reader. |
| 3. Ask about GA, beta, or Early Access, and additional prerequisites | Claude must ask about both, unless the inputs answer them. The page states a release stage only if the inputs give it. | New input gap if no release stage is stated. New `stage` check fails a draft that claims one without support. The template has an optional release stage note and prerequisite. |

The worked example was updated to show the new behavior. New tests cover the `vague` and `stage` checks and the release stage gap. All 10 tests pass.

### What changed in the output

The updated skill was run again on Inputs A, A with notes, B, and C. Compare the run on Input A with notes [before](../test-results/before-review/input-a-with-notes/) and [after](../test-results/final/input-a-with-notes/) the review:

| Topic | Before the review | After the review | Request |
| --- | --- | --- | --- |
| Release stage | Not asked | Question 1, blocks publishing | 3 |
| Standard Hevo steps | On the page, with no question about whether they are correct | Question 8, blocks publishing, and listed under "Statements to confirm" | 1 |
| Whose plan "Enterprise" is, and whether OAuth needs a plan | Assumed | Question 5, blocks publishing | 1 |
| Default frequency: 60 minutes, or 6 hours in Hevo's shared documentation | One question among several | Also listed under "Discrepancies", with both versions | 2 |
| Rate limit | "Hevo pauses and then retries the requests" | "Hevo backs off and retries", as in the input | 2 |
| Historical data | "The first run of the Pipeline ingests historical data ..." | No statement about the first run, because the input does not mention it | 2 |
| Full Load | "Hevo ingests all the data ... in every run" | "Hevo replicates the `activities` and `users` objects using Full Load" | 2 |
| OAuth scopes | "Hevo requests the ... scopes" | "The OAuth scopes are ..." | 2 |
| Interpretations | Not listed | 11 entries under "Statements to confirm" | 1 |

The result for Input C did not change: the skill rejects it. Input B now has 15 questions, including separate ones for the removed `activities` and `users` objects.

### What changed on the Orbitly CRM page

The page was drafted again from the new output, and then edited. Changes from the page that was first submitted:

| Section | First submitted | Now | Request |
| --- | --- | --- | --- |
| Whole page | Open questions were tracked only outside the page. | Eight hidden `ENG-QUESTION` comments mark each point that needs confirmation. Readers do not see them, and they make the publish check fail until they are resolved. | 1 |
| Prerequisites | No mention of a release stage | Flagged for confirmation: GA, beta, or Early Access, and any additional prerequisites | 3 |
| Prerequisites | The Enterprise plan was stated as a fact. | Still stated, and flagged: whose plan it is, and whether OAuth needs one | 1 |
| Configuration steps | Standard steps, not flagged on the page | Flagged for confirmation | 1 |
| API key steps | Advice to save the key "in a secure location like any other password" | "Copy the API key, and save it." The advice is not in the inputs. | 2 |
| Step 5, OAuth | "Log in to Orbitly CRM ... Hevo uses the ... scopes" | No login step, because the input does not describe one. "The OAuth scopes are ..." | 2 |
| Historical Data | "The first run of the Pipeline ingests historical data ..., and loads it to the Destination" | "Hevo ingests historical data for the duration that you specify ..." | 2 |
| Incremental Data | "Once the historical load is complete ..." | Removed. The input does not give this order. | 2 |
| Full Load Data | "in full in every run of the Pipeline" | "using Full Load", as in the input | 2 |
| Source Considerations | "Hevo waits and then retries the requests" | "Hevo backs off and retries" | 2 |
| Revision History | A publication date | `TBC`, because the page cannot be published until the questions are answered | 1 |

These edits to the new draft came from the first version, because the inputs support them: requirements grouped by authentication method, the show-once warning before the API key steps, and the reason for `activities` using Full Load under Source Considerations.

This table records the page at the end of this review. A later [content review](content-review-log.md) moved the eight comments to [open questions](open-questions.md), and set the date.

### What is still a manual check

The `vague` check finds a fixed list of words. It cannot recognize a confident guess. Step 4 of the skill and a human review cover that.
