The Orbitly CRM page is drafted and passes the draft check, but it can't be published yet: 14 questions for engineering are open, and all of them block publishing. The script can't judge whether a sentence is true, clear, or useful, so the page still needs your review.

```
PASS (draft mode): 0 error(s), 8 input gap(s).
```

The revised configuration is missing a lot that the baseline had. **Ask engineering first whether it's the right, complete file**, because that could settle most of Q1–Q10 at once. No baseline values were copied to the page.

## Questions for engineering
1. **API key:** is it still supported? It's listed as a method, but its settings block is gone, including the Enterprise plan requirement.
2. **Ingestion frequency:** what are the default and minimum? The default (15 minutes) is lower than the minimum (30). The baseline default was 60.
3. **`contacts`:** what is its cursor field? It was removed.
4. **`deals`:** what is its primary key? It was removed.
5. **`activities`:** was this object removed intentionally?
6. **`users`:** was this object removed intentionally?
7. **Deleted records:** how does Hevo handle them? The setting was removed.
8. **Rate limit:** is there one, and what happens when it's reached? The setting is commented out.
9. **Historical data:** is it ingested, for how long by default, and can the reader change that? The setting was removed.
10. **OAuth scopes:** is `crm.objects.read` enough? `crm.schemas.read` was removed.
11. **Release stage:** is the connector GA, in beta, or in Early Access, and does it need additional prerequisites?
12. **Frequency by team:** does the default apply to all teams, and is there a maximum or custom range?
13. **Setup steps:** are the standard Hevo steps correct, and what does the reader click to authenticate?
14. **Limitations:** what are they? The configuration states none.

## Discrepancies
- **Within the configuration:**
  - API key is listed but not defined (Q1).
  - The default frequency is below the minimum (Q2).
  - `contacts` is incremental but has no cursor field (Q3).
- **Against standard Hevo text:**
  - The default frequency is 15 minutes, but the style guide cites 6 hours for teams created after Release 2.21 (Q12).
  - The template has a **Historical Sync Duration** field, but the configuration has no such setting (Q9).

## Statements to confirm
- **From the template:** the introduction, account prerequisite, Hevo roles, setup steps, Data Model lead-in, and "New document." entry. The Team Administrator and Pipeline Administrator links also go to the same place.
- **My interpretation of settings:** the two authentication methods and their step 5 instructions, "new and updated records" for incremental objects, and the use of `updated_at` for `deals`.

On the page, the two frequencies, the `contacts` cursor field, the `deals` primary key, and the revision date are marked `TBC`. Source Considerations and Limitations contain only question comments.

When engineering answers, add the facts to the configuration or a notes file, record each answer and its source in `questions.md`, and update the page. Then run the check again with `--publish`.

Files are in drafts/orbitly_crm:
- orbitly-crm.md
- questions.md
