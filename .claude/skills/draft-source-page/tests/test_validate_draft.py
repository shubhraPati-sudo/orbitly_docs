"""Run: python3 -m unittest discover -s .claude/skills/draft-source-page/tests"""
import copy
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL / "scripts"))
import validate_draft as v  # noqa: E402

EXAMPLE = SKILL / "examples/tidewater-desk"
CONFIG = v.load_config(EXAMPLE / "input.yaml")
CONFIG["rate_limit"] = {"requests_per_minute": 70, "on_limit": "backoff_and_retry"}
CONFIG["auth"]["api_key"]["requires_plan"] = "Harbor"
NOTES = (EXAMPLE / "notes.md").read_text(encoding="utf-8")
PAGE = (EXAMPLE / "expected-output.md").read_text(encoding="utf-8").replace(
    "- An API key is available", "- Your account is on the Harbor plan, and an API key is available")

# Each sentence contradicts, or is absent from, the input above.
WRONG = {
    "links": ["[x](https://example.com/a)", "[x](https://docs.hevodata.com.evil.com/)",
              "[x](https://docs.hevodata.com@evil.com/)", "[x](../hubspot/)", "[x][1]\n\n[1]: https://example.com",
              '<a href="//example.com">x</a>', "Write to help@tidewater.com.",
              "Read docs.hevodata.com/sources/tidewater-troubleshooting."],
    "objects": ["Hevo also ingests companies.", "Hevo ingests agents incrementally.",
                "Hevo ingests requests in Full Load mode.",
                "Hevo finds new records using the request_id field."],
    "settings": ["Hevo ingests the `accounts` object.", "The column is __hevo__marked_deleted.",
                 "Hevo requests the desk.requests.read scope.", "You need an API token.",
                 "OAuth requires the Professional plan."],
    "labels": ["Click **Connect Account**.", "Go to Settings > API Access."],
    "values": ["The minimum frequency is 15 minutes.", "The default frequency is 45 minutes.",
               "By default, Hevo ingests data every 45 minutes.", "The limit is 1,000 requests per minute.",
               "The limit is 70 requests per second.", "Hevo fetches 70 records at a time.",
               "Hevo ingests thirty days of data."],
    "vague": ["Hevo may skip some records.", "The sync usually takes a few minutes."],
    "stage": ["Tidewater Desk is in beta.", "This Source is generally available.",
              "This is an Early Access feature."],
    "behavior": ["Hevo deletes the row from your Destination.", "Hevo flags deleted rows for agents.",
                 "If the limit is exceeded, the Pipeline fails.", "You can use an account on any plan."],
}
RIGHT = ["The default frequency is 3 hours.", "Hevo can send 70 API requests per minute.",
         "Hevo does not flag deleted rows for agents."]


def check(page, config=CONFIG, publish=False):
    return {name for name, _ in v.Checker(config, NOTES, page).run(publish)}


def with_sentence(sentence):
    return PAGE.replace("## Source Considerations\n", "## Source Considerations\n\n" + sentence + "\n")


class DraftTests(unittest.TestCase):
    def test_example_passes(self):
        self.assertEqual(check(PAGE), set())

    def test_wrong_sentences_fail(self):
        for name, items in WRONG.items():
            for sentence in items:
                with self.subTest(sentence):
                    self.assertIn(name, check(with_sentence(sentence)))

    def test_right_sentences_pass(self):
        for sentence in RIGHT:
            with self.subTest(sentence):
                self.assertEqual(check(with_sentence(sentence)), set())

    def test_missing_section(self):
        self.assertIn("sections", check(PAGE.replace("## Limitations", "## Notes")))

    def test_missing_object_row(self):
        self.assertIn("objects", check(PAGE.replace("| `agents` | Full Load | `agent_id` | - |\n", "")))

    def test_publish_rejects_open_questions(self):
        self.assertEqual(check(PAGE, publish=True), {"publish"})


class QuestionTests(unittest.TestCase):
    """A page must not pass the publish check because someone removed a question."""
    QUESTIONS = (EXAMPLE / "expected-questions.md").read_text(encoding="utf-8")
    ANSWERED = QUESTIONS.replace("| Open | - |", "| Answered | Confirmed in ticket 12. |")
    CLEAN = v.strip_comments(PAGE).replace("TBC", "Jan-01-2030")

    def run_check(self, page, questions, publish=True, gaps=()):
        return v.Checker(CONFIG, NOTES, page).run(publish, questions, gaps)

    def test_example_register_agrees_with_page(self):
        self.assertEqual(self.run_check(PAGE, self.QUESTIONS, publish=False), [])

    def test_deleting_the_comments_does_not_pass(self):
        errors = self.run_check(self.CLEAN, self.QUESTIONS)
        self.assertEqual({n for n, _ in errors}, {"questions", "publish"})
        self.assertEqual({n for n, _ in self.run_check(self.CLEAN, self.QUESTIONS, publish=False)}, {"questions"})

    def test_deleting_the_question_does_not_pass(self):
        questions = self.QUESTIONS.replace("| Q2 | Name of the column that flags deleted rows | Yes | Open | - |\n", "")
        self.assertTrue(any("Q2" in m for _, m in self.run_check(PAGE, questions, publish=False)))

    def test_publish_needs_the_questions_file(self):
        self.assertTrue(any("--questions" in m for _, m in self.run_check(self.CLEAN, None)))

    def test_answered_without_an_answer_does_not_pass(self):
        questions = self.QUESTIONS.replace("| Open | - |", "| Answered | - |")
        self.assertIn("questions", {n for n, _ in self.run_check(self.CLEAN, questions)})

    def test_input_gaps_do_not_pass(self):
        self.assertTrue(any("gap" in m for _, m in self.run_check(self.CLEAN, self.ANSWERED, gaps=["x"])))

    def test_answered_page_passes(self):
        self.assertEqual(self.run_check(self.CLEAN, self.ANSWERED), [])


class InputTests(unittest.TestCase):
    def test_release_stage_gap(self):
        def asked(notes):
            return any("release stage" in g for g in v.find_gaps(CONFIG, "", notes))
        self.assertTrue(asked(""))
        self.assertFalse(asked("The connector is in beta."))

    def test_conflicting_frequency_is_withheld(self):
        config = copy.deepcopy(CONFIG)
        config["sync"]["default_frequency_minutes"] = 15
        self.assertTrue(any("lower" in g for g in v.find_gaps(config, "")))
        self.assertIn("values", check(PAGE, config))

    def test_absent_setting_is_not_described(self):
        config = copy.deepcopy(CONFIG)
        del config["deletes"]
        self.assertIn("settings", check(PAGE, config))

    def test_removed_object_is_reported(self):
        config = copy.deepcopy(CONFIG)
        config["objects"].pop()
        self.assertIn("REMOVED  objects.agents (was present)", v.compare(CONFIG, config))


if __name__ == "__main__":
    unittest.main()
