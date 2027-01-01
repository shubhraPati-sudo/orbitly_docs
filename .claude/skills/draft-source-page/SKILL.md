---
name: draft-source-page
description: Drafts a Hevo Source setup page in Markdown from a connector configuration file (YAML) and optional engineering notes, checks the draft with a validation script, and lists open questions for engineering. Use when a writer asks to draft, generate, or regenerate a Source or connector setup page from a config. Not for Destination pages.
---

# Draft a Hevo Source setup page

Turn a connector configuration into a draft Source page in which every fact comes from the inputs. A gap that is flagged is a good result. A gap that is filled with a guess is a failure.

Three rules apply to both the page and the questions:

1. **Flag anything uncertain.** Do not write vague phrasing, made-up information, or guesses. Flag each one for confirmation.
2. **Align strictly with the input.** Do not deviate from it. If the inputs disagree with each other, or with standard Hevo text, flag the discrepancy.
3. **Ask about availability.** Unless the inputs say so, ask whether the connector is generally available (GA), in beta, or in Early Access, and whether it needs any additional prerequisites.

## Inputs

- **Configuration** (required): a YAML file with `type: source`.
- **Engineering notes** (optional): a Markdown or text file, such as a ticket export.
- **Baseline** (optional): the previous configuration of the same connector. If the writer does not give one, look for another YAML file in the same folder with the same `connector` value.
- **Output directory** (optional): the default is `drafts/<connector>/`.

Paths such as `scripts/` below are relative to this skill's folder.

## Steps

### 1. Check the input

Run:

    python3 scripts/validate_draft.py --check-input --config <config> [--notes <notes>] [--baseline <previous-config>]

- **Exit code 2**: the input cannot produce a Source page, for example because it is a Destination. Stop. Do not write a page. Tell the writer why, and quote the script's message.
- **Exit code 0**: continue. Turn every `GAP` line into a question for engineering. With a baseline, also ask whether each `REMOVED` or `CHANGED` setting is intentional. Group related lines, for example one question for each removed object.

Use the baseline only to ask questions. Never copy a value from it into the page, and never describe a removed object or setting on the page.

### 2. Read the sources

1. Read the configuration, including its comments, and the notes.
2. Read `references/house-style.md` and `assets/page-template.md`.
3. Look at `examples/tidewater-desk/` for a worked input and output.

### 3. Draft the page

Write `<output>/<connector-with-hyphens>.md` from the template.

- Use only facts from the configuration and the notes. Do not use general knowledge of the product, another connector's page, the baseline, or any other configuration file.
- Fill or delete every `{{placeholder}}` and every `IF` block. Leave no template comments.
- Keep the standard Hevo UI steps in the template as they are. Do not invent connector-specific field names or buttons.
- State each fact as the input states it. You may turn a setting into a sentence, but do not add a cause, a result, or a detail that the input does not give. For example, write "backs off and retries" for `backoff_and_retry`; do not write "pauses for a few seconds".
- Do not use vague words, such as "may", "usually", "some", "various", or "etc." If the input itself is vague, leave the statement out and ask for the exact fact.
- If the configuration and the notes disagree, publish neither version, and ask which is correct.
- State a release stage or an additional prerequisite only if the inputs give it. Otherwise, put an `ENG-QUESTION` comment about both under Prerequisites.
- The standard Hevo UI steps come from the template, not from the input. Put one `ENG-QUESTION` comment in the configuration section that asks engineering to confirm them for this connector.
- Treat a commented-out setting as absent, and ask about it.
- If a value is missing or contradictory, leave out the sentence. If a table cell needs the value, write `TBC`.
- Put `<!-- ENG-QUESTION Q1: ... -->` on its own line where the missing fact belongs. Use the ID that the question has in `questions.md`.
- Keep required sections even when they are empty of facts: add an `ENG-QUESTION` comment.
- Do not publish anything the notes call undecided, and do not suggest a likely value.
- Leave out internal details that a reader does not act on, such as an HTTP header name.

### 4. Compare the draft with the input

Read the draft one sentence at a time, and find the setting or note that supports each one. Then act on the result:

- **Supported**: keep it.
- **Standard Hevo text from the template**: keep it, and list it under "Statements to confirm".
- **Says more, less, or something different than the input**: correct it to match the input.
- **Not supported, vague, or a guess**: remove it from the page, and add a question.

### 5. List the questions

Write `<output>/questions.md` with these sections:

- **Questions**: a numbered list, most serious first. Always include the release stage and additional prerequisites, unless the inputs answer both.
- **Status**: a table with one row for each question, in the same order, with exactly these columns: `| ID | Question | Blocks publishing | Status | Answer and source |`. IDs are `Q1`, `Q2`, and so on. Status is `Open`, and the answer is `-`. Use a short form of the question.
- **Discrepancies**: every conflict within the inputs, or between the inputs and standard Hevo text, with both versions quoted. Write "None found" if there are none.
- **Statements to confirm**: every statement on the page that comes from the template or is your interpretation of a setting, with the reason.

Keep the questions themselves precise. For each question, give the gap or conflict, where it is in the input, how it affects the page, and **Blocks publishing: Yes** or **No**.

A question blocks publishing if the page could be wrong, or a reader could not finish the setup, without the answer. Every blocking question must have an `ENG-QUESTION` comment with its ID in the page. Questions about removed objects or settings always block publishing.

### 6. Validate

Run:

    python3 scripts/validate_draft.py --config <config> [--notes <notes>] --draft <page> --questions <output>/questions.md

Fix every `ERROR` in the draft, and run it again until it passes. Never change the inputs or the script to make a draft pass. If you think an error is a false positive, tell the writer.

### 7. Report

Give the writer the file paths, the final validator output, the questions, the discrepancies, and the statements to confirm. Say that the page is a draft: the script cannot judge whether a sentence is true, clear, or useful.

## Publishing

Before publishing, the writer runs the same command with `--publish`. The check passes only if:

- Every blocking question has the status `Answered`, with the answer and its source.
- No `ENG-QUESTION` comment or `TBC` value is left in the page.
- The configuration and the notes have no gaps.

Never remove a comment, delete a question, or mark a question `Answered` to make the check pass. Only an answer from engineering closes a question: record the answer and its source, add the fact to the configuration or the notes, and update the page.
