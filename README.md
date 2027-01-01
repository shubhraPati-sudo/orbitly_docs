# Orbitly docs

Source documentation for Orbitly CRM, and a Claude Code skill that drafts Hevo Source setup pages from connector configuration files.

| Path | Contents |
| --- | --- |
| `.claude/skills/draft-source-page/` | The skill |
| `docs/sources/` | Published pages |
| `inputs/` | Connector configurations, engineering notes, and the AI draft under review |
| `test-results/` | Actual skill output and validator results for each input |
| `submission/parts-3-and-5.md` | Test report and AI draft review |
| `submission/skill-review-log.md` | What each human review of the skill changed, and why |
| `submission/review-history.md` | **Start here for the review record:** every review and iteration in one place |
| `submission/content-review-log.md` | What the content review changed on the Orbitly CRM page |
| `submission/open-questions.md` | Questions that engineering must answer before the page is merged |

## Install

You need [Claude Code](https://code.claude.com/docs/en/overview) and Python 3.9 or later.

1. Clone this repository.
2. Install the one dependency: `python3 -m pip install pyyaml`
3. Open the repository folder in Claude Code. The skill is a project skill, so it loads without further setup.

To use the skill in another repository, copy the `draft-source-page` folder to that repository's `.claude/skills/` folder.

## Draft a page

1. Save the connector configuration in `inputs/`. Save any engineering notes as a Markdown file.
2. In Claude Code, run:

   ```
   /draft-source-page inputs/orbitly_crm.yaml --notes inputs/orbitly_ticket_notes.md
   ```

   If engineering sent a revised configuration, add the previous one with `--baseline <file>`. The skill then asks about every setting that was removed or changed.

3. Read the two files in `drafts/<connector>/`:
   - `<connector>.md`: the draft page, with `ENG-QUESTION` comments where a fact is missing.
   - `questions.md`: the questions to send to engineering, any discrepancies in the inputs, and the statements on the page that need confirmation. It always asks about the release stage (GA, beta, or Early Access) if the inputs do not give one.
4. Get the answers from engineering. For each one, add the fact to the configuration or the notes, and update the page. In the Status table of `questions.md`, set the question to `Answered`, and give the answer and its source. Then remove the question's comment from the page.
5. Check the page before you publish it:

   ```
   python3 .claude/skills/draft-source-page/scripts/validate_draft.py \
     --config inputs/orbitly_crm.yaml --notes inputs/orbitly_ticket_notes.md \
     --draft drafts/orbitly_crm/orbitly-crm.md \
     --questions drafts/orbitly_crm/questions.md --publish
   ```

   The check fails if a blocking question is open, an open question has lost its comment, or the inputs still have gaps. Removing a comment does not make it pass.

6. Move the page to `docs/sources/`, keep the questions file with it in the pull request, and open the pull request. `drafts/` is not committed.

If the input is not a Source configuration, the skill stops and does not write a page.

### What the validator can and cannot do

It checks names, values with their units, object modes, UI labels, links, required sections, and a few known behaviors, such as deletes and rate limits. It also rejects vague words and release stages that the inputs do not state. It **cannot** tell whether a sentence is true, clear, or complete. For example, it does not notice a missing "account admin" requirement. It also trusts the questions file: it cannot tell whether a recorded answer is real, or whether someone deleted both a question and its comment. Review changes to that file in the pull request, and always review the page against the inputs.

## Update the skill

| To change | Edit |
| --- | --- |
| The workflow or drafting rules | `SKILL.md` |
| Page structure or standard Hevo UI steps | `assets/page-template.md` |
| Writing style | `references/house-style.md` |
| Pages that a draft may link to | `references/verified-links.txt` (open the page first) |
| Checks | `scripts/validate_draft.py`, with a test in `tests/` |

After any change:

1. Run the tests: `python3 -m unittest discover -s .claude/skills/draft-source-page/tests`
2. If you changed the template, update `examples/tidewater-desk/expected-output.md` to match.
3. Run the skill on a complete, an incomplete, and a Destination configuration, such as the three in `inputs/`, and read the output.
4. If the change comes from a review, record it in `submission/skill-review-log.md`.
5. Open a pull request. Explain which failure the change fixes.
