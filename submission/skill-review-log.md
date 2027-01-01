# Skill review log

This log records each human review of the `draft-source-page` skill: what the reviewer asked for, what changed in the skill, and what changed in its output. Add the newest review at the top.

## Review 2: 2027-01-01 (UTC)

| | |
| --- | --- |
| **Reviewer** | [shubhraPati-sudo](https://github.com/shubhraPati-sudo) |
| **Reviewed** | The publish check, after a page passed it with open questions |
| **Decision** | Make the check stricter |
| **Implemented by** | Claude Code, from the reviewer's instructions |

### What the reviewer found

During the content review of the Orbitly CRM page, Claude Code moved the open questions out of the page. The publish check then passed, although no question had been answered. The reviewer rejected the result, because it "deviates from the sanity check that blocks a publish", and then asked for a stricter check.

The cause: the check only counted `ENG-QUESTION` comments, so removing the comments was enough to pass.

### What changed in the skill

- **Question register:** `questions.md` now has a Status table. Each question has an ID, and the comment in the page uses the same ID.
- **Missing comments are errors:** if a blocking question is open and its comment is not in the page, even the draft check fails.
- **Answers are required:** the publish check passes only when every blocking question is marked `Answered`, with an answer and its source.
- **Input gaps block publishing:** for example, a missing release stage. Before, a gap was only a message.
- **Rule for Claude:** `SKILL.md` now says never to remove a comment, delete a question, or mark a question as answered to make the check pass.

### Evidence

The same mistake was repeated on purpose. Every comment was removed from the skill's new draft for Input A with notes, and the `TBC` date was filled in:

| Version of the check | Result |
| --- | --- |
| Before | PASS: 0 errors |
| After | FAIL: 8 errors |

Seven new tests cover these cases. All 17 tests pass. The updated skill was run again on all inputs, and the results are in [`test-results/final/`](../test-results/final/).

### What the check still cannot do

It trusts the questions file. It cannot tell whether a recorded answer is real, or whether someone deleted both a question and its comment. Both changes are visible in the pull request, so a reviewer must check them.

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

The updated skill was run again on Inputs A, A with notes, B, and C. Compare the run on Input A with notes [before](../test-results/before-review/input-a-with-notes/) and [after](../test-results/after-skill-review/input-a-with-notes/) the review:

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

The result for Input C did not change: the skill rejects it. Input B had 15 questions in that run, including separate ones for the removed `activities` and `users` objects.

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

This table records the page at the end of this review. A later [content review](content-review-log.md) kept the eight comments, added four, and set the date.

### What is still a manual check

The `vague` check finds a fixed list of words. It cannot recognize a confident guess. Step 4 of the skill and a human review cover that.
