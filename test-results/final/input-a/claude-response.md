I've drafted the Orbitly CRM Source page, but it isn't ready to publish: 8 of the 10 questions for engineering block it. The configuration was the only input. I found no engineering notes or earlier configuration in `inputs/`.

**Validator output:** `PASS (draft mode): 0 error(s), 0 input gap(s).`

The script can't judge whether a sentence is true, clear, or useful, so the page still needs your review.

**These questions block publishing:**
1. Where does a user create an API key, who can create it, and is it shown only once? The page has no "Creating an API Key" section until this is answered.
2. What are the screens, field labels, and buttons for each authentication method?
3. Which Orbitly CRM role or permission does a user need to authorize Hevo using OAuth?
4. Is "Enterprise" an Orbitly CRM plan or a Hevo plan? The configuration doesn't say.
5. Does the 365-day historical sync duration also limit `activities` and `users`, which are Full Load objects?
6. Do the 60-minute default and 30-minute minimum frequencies apply to all teams, and what are the maximum and the custom range? Our house style guide notes that Hevo's shared page gives a 6-hour default for newer teams.
7. What is the name of the column that flags deleted rows, and what value does it contain?
8. Which historical sync durations can the user select, and can the value be changed after the Pipeline is created?

**These don't block publishing:**

9. Does the rate limit of 100 requests per minute apply to an account, a user, or an API key?
10. What happens in the Destination when an `activities` or `users` record is deleted?

Each blocking question is marked in the page with an `ENG-QUESTION` comment. The revision date is `TBC` for you to fill in.

Once the answers are in and the comments are resolved, run this before publishing:

```
python3 .claude/skills/draft-source-page/scripts/validate_draft.py --config inputs/orbitly_crm.yaml --draft drafts/orbitly_crm/orbitly-crm.md --publish
```

If engineering sends the answers as a notes file, add `--notes <file>` so the script can check the new facts against it.

Files are in `drafts/orbitly_crm/`:
- orbitly-crm.md
- questions.md
