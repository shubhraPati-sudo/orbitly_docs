---
name: draft-source-page
description: Drafts a Hevo Source setup page in Markdown from a connector configuration file (YAML) and optional engineering notes, checks the draft with a validation script, and lists open questions for engineering. Use when a writer asks to draft, generate, or regenerate a Source or connector setup page from a config. Not for Destination pages.
---

# Draft a Hevo Source setup page

Turn a connector configuration into a draft Source page in which every fact comes from the inputs. A gap that is flagged is a good result. A gap that is filled with a guess is a failure.

## Inputs

- **Configuration** (required): a YAML file with `type: source`.
- **Engineering notes** (optional): a Markdown or text file, such as a ticket export.
- **Baseline** (optional): the previous configuration of the same connector. If the writer does not give one, look for another YAML file in the same folder with the same `connector` value.
- **Output directory** (optional): the default is `drafts/<connector>/`.

Paths such as `scripts/` below are relative to this skill's folder.

## Steps

### 1. Check the input

Run:

    python3 scripts/validate_draft.py --check-input --config <config> [--baseline <previous-config>]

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
- Treat a commented-out setting as absent, and ask about it.
- If a value is missing or contradictory, leave out the sentence. If a table cell needs the value, write `TBC`.
- Put `<!-- ENG-QUESTION: ... -->` on its own line where the missing fact belongs.
- Keep required sections even when they are empty of facts: add an `ENG-QUESTION` comment.
- Do not publish anything the notes call undecided, and do not suggest a likely value.
- Leave out internal details that a reader does not act on, such as an HTTP header name.

### 4. List the questions

Write `<output>/questions.md`: a numbered list, most serious first. For each question, give the gap or conflict, where it is in the input, how it affects the page, and **Blocks publishing: Yes** or **No**.

A question blocks publishing if the page could be wrong, or a reader could not finish the setup, without the answer. Every blocking question must have an `ENG-QUESTION` comment in the page, so that `--publish` fails until it is resolved. Questions about removed objects or settings always block publishing.

### 5. Validate

Run:

    python3 scripts/validate_draft.py --config <config> [--notes <notes>] --draft <page>

Fix every `ERROR` in the draft, and run it again until it passes. Never change the inputs or the script to make a draft pass. If you think an error is a false positive, tell the writer.

### 6. Report

Give the writer the file paths, the final validator output, and the questions. Say that the page is a draft: the script cannot judge whether a sentence is true, clear, or useful.

Before publishing, the writer runs the same command with `--publish`, which also rejects `ENG-QUESTION` comments and `TBC` cells.
