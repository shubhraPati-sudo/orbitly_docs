#!/usr/bin/env python3
"""Check a drafted Hevo Source page against the inputs it was drafted from.

Usage:
  validate_draft.py --check-input --config C.yaml [--baseline OLD.yaml]
  validate_draft.py --config C.yaml [--notes N.md] --draft D.md --questions Q.md [--publish]

Exit codes: 0 = pass, 1 = the draft has errors, 2 = the input is unusable.

The script compares values, names, and a few known behaviors. It cannot prove
that a sentence is true, so a pass does not replace a review.
"""
import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is not installed. Run: python3 -m pip install pyyaml")

SKILL_DIR = Path(__file__).resolve().parent.parent
MODES = {"incremental": "Incremental", "full_load": "Full Load"}
TO_MINUTES = {"minute": 1, "min": 1, "hour": 60, "hr": 60, "day": 1440,
              "week": 10080, "month": 43200, "year": 525600}
NUMBER_WORDS = {w: str(i) for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve".split())}
NUMBER_WORDS.update({"fifteen": "15", "twenty": "20", "thirty": "30",
                     "forty-five": "45", "sixty": "60", "ninety": "90"})
# Object names that other CRM and support tools have. A draft that mentions one
# that the input does not contain has probably borrowed it from another product.
COMMON_OBJECTS = ("companies", "tickets", "leads", "opportunities", "campaigns",
                  "invoices", "conversations", "organizations")


# Words that hide a missing fact. The writer must find the fact or ask for it.
VAGUE = (r"\b(may|might|maybe|perhaps|possibly|probably|likely|usually|typically|generally|normally|"
         r"often|sometimes|approximately|roughly|various|several|some|certain|a few|etc|and so on|"
         r"as needed|if needed|if necessary|as appropriate|soon|shortly|periodically|regularly)\b")
STAGES = {"GA": r"\bGA\b|\bgenerally available\b|\bgeneral availability\b",
          "beta": r"\bbeta\b",
          "Early Access": r"\bearly[ _-]access\b"}


class InputError(Exception):
    """The configuration cannot produce a Source page."""


# ---------- input ----------

def load_config(path):
    try:
        config = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as err:
        raise InputError(f"Cannot read {path}: {err}")
    if not isinstance(config, dict):
        raise InputError(f"{path} is not a connector configuration.")
    kind = config.get("type")
    if kind != "source":
        raise InputError(f"'type' is '{kind}', not 'source'. "
                         "This skill drafts Source pages only.")
    missing = [k for k in ("connector", "display_name", "objects") if not config.get(k)]
    if missing:
        raise InputError("Missing required keys: " + ", ".join(missing))
    return config


def find_gaps(config, raw, notes=""):
    """Return (message, ...) for everything that engineering must confirm."""
    gaps = []
    auth = config.get("auth") or {}
    methods = auth.get("methods") or []
    if not methods:
        gaps.append("auth.methods is missing.")
    for method in methods:
        if not auth.get(method):
            gaps.append(f"auth.methods lists '{method}', but there is no auth.{method} block.")
    for obj in config["objects"]:
        name = obj.get("name", "(unnamed)")
        if not obj.get("primary_key"):
            gaps.append(f"objects.{name} has no primary_key.")
        if obj.get("replication") not in MODES:
            gaps.append(f"objects.{name} has a missing or unknown replication mode.")
        if obj.get("replication") == "incremental" and not obj.get("cursor_field"):
            gaps.append(f"objects.{name} is incremental but has no cursor_field.")
    for key in ("deletes", "rate_limit", "sync", "historical_sync"):
        if not config.get(key):
            commented = re.search(rf"^\s*#\s*{key}\s*:", raw, re.M)
            gaps.append(f"{key} is " + ("commented out." if commented else "missing."))
    names = {o.get("name") for o in config["objects"]}
    for name in (config.get("deletes") or {}).get("supported_objects") or []:
        if name not in names:
            gaps.append(f"deletes.supported_objects lists '{name}', which is not in objects.")
    stated = re.sub(r"(?m)#.*$", "", raw) + "\n" + notes
    if not any(re.search(p, stated, re.I) for p in STAGES.values()):
        gaps.append("The release stage is not stated. Ask whether the connector is GA, beta, or "
                    "Early Access, and whether it needs additional prerequisites.")
    if frequency_conflict(config):
        sync = config["sync"]
        gaps.append(f"sync.default_frequency_minutes ({sync['default_frequency_minutes']}) is lower "
                    f"than sync.min_frequency_minutes ({sync['min_frequency_minutes']}). "
                    "Publish neither value until this is resolved.")
    return gaps


def frequency_conflict(config):
    sync = config.get("sync") or {}
    low, default = sync.get("min_frequency_minutes"), sync.get("default_frequency_minutes")
    return low is not None and default is not None and default < low


def flatten(node, path=""):
    """Map each setting to its value. Objects are keyed by name, not by position."""
    if isinstance(node, dict):
        out = {}
        for key, value in node.items():
            out.update(flatten(value, f"{path}.{key}" if path else str(key)))
        return out
    if isinstance(node, list) and node and all(isinstance(i, dict) and "name" in i for i in node):
        out = {}
        for item in node:
            out[f"{path}.{item['name']}"] = "present"
            rest = {k: v for k, v in item.items() if k != "name"}
            out.update(flatten(rest, f"{path}.{item['name']}"))
        return out
    return {path: node}


def compare(baseline, config):
    """Return what changed since the baseline. An unexplained removal is a question."""
    old, new = flatten(baseline), flatten(config)
    changes = []
    for path in old:
        if path not in new:
            changes.append(f"REMOVED  {path} (was {old[path]})")
        elif old[path] != new[path]:
            changes.append(f"CHANGED  {path}: {old[path]} -> {new[path]}")
    return changes + [f"ADDED    {path} ({new[path]})" for path in new if path not in old]


def scalars(node):
    """Yield every key and value in the configuration as text."""
    if isinstance(node, dict):
        for key, value in node.items():
            yield str(key)
            yield from scalars(value)
    elif isinstance(node, list):
        for value in node:
            yield from scalars(value)
    elif node is not None:
        yield str(node)


# ---------- draft helpers ----------

def strip_comments(text):
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def section(text, title):
    match = re.search(rf"^##\s+{re.escape(title)}\s*$(.*?)(?=^##\s|\Z)", text,
                      re.M | re.S | re.I)
    return match.group(1) if match else ""


def plain(text):
    """Drop link targets, bare URLs, and emphasis marks. Keep the words."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<?https?://\S+", "", text)
    return text.replace("**", "").replace("`", "")


def sentences(text):
    out = []
    for line in plain(text).splitlines():
        line = re.sub(r"^\s*(?:[-*+]|\d+\.|#+)\s+", "", line).strip()
        if line and not line.startswith("|"):
            out += [s.strip() for s in re.split(r"(?<=[.!?:])\s+", line) if s.strip()]
    return out


def table_rows(text):
    rows = [[c.strip().strip("`") for c in line.strip().strip("|").split("|")]
            for line in text.splitlines() if line.strip().startswith("|")]
    return [r for r in rows if not all(re.fullmatch(r":?-+:?", c) for c in r)]


def load_questions(text):
    """Read the Status table in the questions file: {ID: (blocks, status, answer)}."""
    for block in re.split(r"\n\s*\n", text):
        rows = table_rows(block)
        if rows and {"id", "blocks publishing", "status", "answer and source"} <= {c.lower() for c in rows[0]}:
            header = [c.lower() for c in rows[0]]
            cells = [dict(zip(header, row)) for row in rows[1:]]
            return {c["id"]: (c.get("blocks publishing", ""), c.get("status", ""),
                              c.get("answer and source", "")) for c in cells}
    return {}


def has_word(word, text):
    return re.search(rf"(?<![\w.]){re.escape(word)}(?![\w])", text, re.I) is not None


def is_negated(sentence):
    return re.search(r"\b(not|no|except|never|neither|only|without)\b", sentence, re.I) is not None


# ---------- checks ----------

class Checker:
    def __init__(self, config, notes, draft):
        self.config, self.notes = config, notes
        self.raw = draft
        self.text = strip_comments(draft)
        self.name = config["display_name"]
        self.objects = {o["name"]: o for o in config["objects"]}
        self.tokens = set(scalars(config))
        template = (SKILL_DIR / "assets/page-template.md").read_text(encoding="utf-8")
        self.template = template.replace("{{display_name}}", self.name)
        links = (SKILL_DIR / "references/verified-links.txt").read_text(encoding="utf-8")
        self.verified = {l.strip() for l in links.splitlines() if l.strip() and l[0] != "#"}
        # Revision dates and release numbers never come from the configuration.
        self.body = re.sub(r"^##\s+Revision History.*", "", self.text, flags=re.M | re.S | re.I)
        self.errors = []

    def error(self, check, message):
        if (check, message) not in self.errors:
            self.errors.append((check, message))

    def run(self, publish=False, questions=None, gaps=()):
        for check in (self.sections, self.links, self.object_table, self.object_prose,
                      self.identifiers, self.labels, self.numbers, self.absent_settings,
                      self.behaviors, self.vague, self.stage, self.duplicates, self.leftovers):
            check()
        if questions is not None:
            self.register(questions)
        if publish:
            self.publishable(questions, gaps)
        return self.errors

    def sections(self):
        required = ["Prerequisites", f"Configuring {self.name} as a Source", "Data Replication",
                    "Data Model", "Source Considerations", "Limitations", "Revision History"]
        if not re.search(rf"^#\s+{re.escape(self.name)}\s*$", self.text, re.M):
            self.error("sections", f"The page title must be '# {self.name}'.")
        found = [h.strip() for h in re.findall(r"^##\s+(.+)$", self.text, re.M)]
        for title in required:
            if title not in found:
                self.error("sections", f"Missing section '## {title}'.")
        present = [h for h in found if h in required]
        if present != [t for t in required if t in found]:
            self.error("sections", "Required sections are out of order or repeated.")

    def links(self):
        targets = re.findall(r"\]\(\s*<?([^)\s>]+)", self.text)
        targets += re.findall(r"^\s*\[[^\]]+\]:\s*<?(\S+?)>?\s*$", self.text, re.M)
        targets += re.findall(r"(?:href|src)\s*=\s*[\"']([^\"']+)", self.text, re.I)
        targets += re.findall(r"(?:https?:)?//[^\s)>\"'\]]+", self.text)
        # Addresses written without a scheme, such as docs.hevodata.com/page.
        targets += re.findall(r"(?<![\w/.])(?:[a-z0-9-]+\.)+(?:com|io|net|org|dev|co|ai|app|cloud)\b(?:/[^\s)>\]]*)?",
                              self.text, re.I)
        for target in dict.fromkeys(t.rstrip(".,;:") for t in targets):
            if target.startswith("#"):
                continue
            full = target if "//" in target else "https://" + target
            host = urlparse(full).hostname
            if host != "docs.hevodata.com":
                self.error("links", f"'{target}' is not a full link to docs.hevodata.com.")
            elif full not in self.verified:
                self.error("links", f"'{target}' is not in verified-links.txt. "
                                    "Confirm that the page exists.")

    def object_table(self):
        rows = table_rows(section(self.text, "Data Model"))
        if not rows:
            self.error("objects", "The Data Model section has no object table.")
            return
        header, listed = [h.lower() for h in rows[0]], []
        for row in rows[1:]:
            cells = dict(zip(header, row))
            name = cells.get("object", "")
            listed.append(name)
            if name not in self.objects:
                self.error("objects", f"'{name}' is in the Data Model table but not in the input.")
                continue
            obj = self.objects[name]
            for column, expected in (("mode", MODES.get(obj.get("replication"))),
                                     ("primary key", obj.get("primary_key")),
                                     ("cursor field", obj.get("cursor_field"))):
                if expected is None:
                    full_load = column == "cursor field" and obj.get("replication") == "full_load"
                    expected = "-" if full_load else "TBC"
                actual = cells.get(column, "(no column)")
                if actual != expected:
                    self.error("objects", f"{name}, {column}: the draft has '{actual}'; "
                                          f"expected '{expected}'.")
        for name in self.objects:
            if name not in listed:
                self.error("objects", f"'{name}' is in the input but not in the Data Model table.")

    def object_prose(self):
        for sentence in sentences(self.body):
            low = sentence.lower()
            for name in COMMON_OBJECTS:
                if name not in self.objects and name not in self.notes and has_word(name, low):
                    self.error("objects", f"'{name}' is not an object in the input: \"{sentence}\"")
            cursors = {o.get("cursor_field") for o in self.objects.values()}
            for field in re.findall(r"(\w+) field", low):
                if field in self.tokens and field not in cursors and re.search(
                        r"\b(new|updated|incremental\w*)\b", low):
                    self.error("objects", f"'{field}' is not a cursor field: \"{sentence}\"")
            incremental, full = "incremental" in low, "full load" in low
            if incremental == full or is_negated(sentence):
                continue
            wanted = "incremental" if incremental else "full_load"
            for name, obj in self.objects.items():
                if has_word(name, low) and obj.get("replication") != wanted:
                    self.error("objects", f"'{name}' is {obj.get('replication')} in the input: "
                                          f"\"{sentence}\"")

    def identifiers(self):
        known = lambda t: t in self.tokens or has_word(t, self.notes)
        for token in re.findall(r"`([^`\n]+)`", self.body):
            if not known(token):
                self.error("settings", f"`{token}` is not in the input.")
        prose = plain(self.body)
        for token in re.findall(r"\b\w*[a-z0-9]_\w+\b|\b__\w+\b|\b[a-z]+(?:\.[a-z]+){2,}\b", prose):
            if not known(token) and not token.endswith(".com"):  # links() checks addresses
                self.error("settings", f"'{token}' is not in the input.")
        if re.search(r"\bAPI tokens?\b", prose, re.I) and "api token" not in self.notes.lower():
            self.error("settings", "The input has an API key, not an API token.")
        for plan in re.findall(r"\b([A-Z]\w+) plan\b", prose):
            if not known(plan):
                self.error("settings", f"The plan '{plan}' is not in the input.")

    def labels(self):
        """Bold text is a UI label, so it must come from the template or the inputs."""
        allowed = set(re.findall(r"\*\*(.+?)\*\*", self.template))
        for label in re.findall(r"\*\*(.+?)\*\*", self.body):
            if label not in allowed and not has_word(label, self.notes) and label not in self.tokens:
                self.error("labels", f"The label '{label}' is not in the template or the inputs.")
        step = r"[A-Z][\w&]*(?: [A-Z][\w&]*)*"
        for path in re.findall(rf"{step}(?: > {step})+", plain(self.body)):
            if path not in self.notes:
                self.error("labels", f"The navigation path '{path}' is not in the inputs.")

    def numbers(self):
        """Each number must have the right value and the right unit for its setting."""
        sync = {} if frequency_conflict(self.config) else self.config.get("sync") or {}
        default, low = sync.get("default_frequency_minutes"), sync.get("min_frequency_minutes")
        rate = (self.config.get("rate_limit") or {}).get("requests_per_minute")
        days = (self.config.get("historical_sync") or {}).get("default_days")
        history = {days * 1440} if days else set()
        if days == 365:
            history.add(TO_MINUTES["year"])
        in_notes = set(re.findall(r"\d+", self.notes))
        unit = r"(minute|min|hour|hr|day|week|month|year)s?\b"

        text = plain(self.body).replace("-minute", " minute").replace("-day", " day")
        text = re.sub(r"(?<=\d),(?=\d{3})", "", text)
        text = re.sub(r"\b(?:an? |one )?(hundred|thousand)\b",
                      lambda m: {"hundred": "100", "thousand": "1000"}[m[1].lower()], text, flags=re.I)
        text = re.sub(r"\b(" + "|".join(NUMBER_WORDS) + rf")\b(?=\s+{unit})",
                      lambda m: NUMBER_WORDS[m[1].lower()], text, flags=re.I)
        cells = [c for row in table_rows(text) for c in row]
        for sentence in sentences(text) + cells:
            words = sentence.lower()
            for match in re.finditer(r"(?<![\w.])\d+(?:\.\d+)?", sentence):
                value, after = match[0], sentence[match.end():]
                duration = re.match(rf"\s*{unit}", after, re.I)
                requests = re.match(r"\s+(?:API\s+)?(?:requests|calls)\b(?:\s+(?:per|an?|every)\s+(\w+))?",
                                    after, re.I)
                if duration:
                    allowed = {default, low} | history
                    if "default" in words and "minimum" not in words:
                        allowed = {default} | history
                    elif "minimum" in words and "default" not in words:
                        allowed = {low}
                    ok = float(value) * TO_MINUTES[duration[1].lower()] in allowed
                elif requests:
                    ok = rate is not None and float(value) == rate and requests[1] == "minute"
                else:
                    ok = False
                if not ok and value not in in_notes:
                    shown = value + (duration or requests or [""])[0]
                    self.error("values", f"'{shown}' does not match the input: \"{sentence}\"")

        rows = table_rows(section(self.text, "Data Replication"))
        if len(rows) > 1:
            cells = dict(zip([h.lower() for h in rows[0]], rows[1]))
            for column, key in (("default ingestion frequency", "default_frequency_minutes"),
                                ("minimum ingestion frequency", "min_frequency_minutes")):
                expected = f"{sync[key]} minutes" if key in sync else "TBC"
                if cells.get(column) != expected:
                    self.error("values", f"{column}: the draft has '{cells.get(column)}'; "
                                         f"expected '{expected}'.")

    def absent_settings(self):
        """A topic whose setting is absent from the input must not be described."""
        topics = {"deletes": r"\bdelet(e|es|ed|ion|ions)\b", "rate_limit": r"\brate limit|requests per minute",
                  "historical_sync": r"\bhistorical (data|sync|load)"}
        for key, pattern in topics.items():
            if self.config.get(key):
                continue
            for sentence in sentences(self.body):
                if re.search(pattern, sentence, re.I) and not re.search(pattern, self.notes, re.I):
                    self.error("settings", f"{key} is not in the input: \"{sentence}\"")

    def behaviors(self):
        """Statements that contradict a known behavior in the configuration."""
        deletes = self.config.get("deletes") or {}
        supported = deletes.get("supported_objects") or []
        rate_limit = self.config.get("rate_limit") or {}
        plan = ((self.config.get("auth") or {}).get("api_key") or {}).get("requires_plan")
        for sentence in sentences(self.body):
            low = sentence.lower()
            negated = is_negated(sentence)
            if deletes.get("method") == "soft_delete_flag" and not negated and re.search(
                    r"hevo (also )?(deletes|removes)|(deleted|removed) from (your|the) destination", low):
                self.error("behavior", f"Deleted rows are flagged, not removed: \"{sentence}\"")
            if deletes and set(supported) != set(self.objects) and re.search(
                    r"\ball (the )?objects\b", low) and not negated:
                self.error("behavior", f"Not every object supports deletes or behaves the same: \"{sentence}\"")
            if deletes and re.search(r"\bflag", low) and not negated:
                for name in self.objects:
                    if name not in supported and has_word(name, low):
                        self.error("behavior", f"Deletes are not supported for '{name}': \"{sentence}\"")
            if rate_limit.get("on_limit") == "backoff_and_retry" and not negated and re.search(
                    r"(limit|exceed).*\b(fails?|stops?)\b", low):
                self.error("behavior", f"Hevo backs off and retries at the limit: \"{sentence}\"")
            if re.search(r"\bany plan\b", low) and plan:
                self.error("behavior", f"API key authentication requires the {plan} plan: \"{sentence}\"")
        if plan and not has_word(plan, section(self.text, "Prerequisites")):
            self.error("settings", f"Prerequisites does not mention the {plan} plan (auth.api_key.requires_plan).")

    def vague(self):
        for sentence in sentences(self.body):
            for word in re.findall(VAGUE, sentence, re.I):
                self.error("vague", f"'{word}' is vague. State the fact, or ask for it: \"{sentence}\"")

    def stage(self):
        source = " ".join(self.tokens) + " " + self.notes
        for name, pattern in STAGES.items():
            if re.search(pattern, self.body, re.I) and not re.search(pattern, source, re.I):
                self.error("stage", f"The inputs do not say that the release stage is {name}.")

    def duplicates(self):
        seen = set()
        for sentence in sentences(self.body):
            key = sentence.lower()
            if len(key.split()) > 6 and key in seen:
                self.error("duplicates", f"Repeated sentence: \"{sentence}\"")
            seen.add(key)

    def leftovers(self):
        for item in re.findall(r"\{\{.*?\}\}", self.raw, re.S):
            self.error("template", f"Unfilled placeholder: {item}")
        if re.search(r"<!--\s*(IF|END IF)\b", self.raw):
            self.error("template", "Template IF comments are still in the page.")

    def register(self, text):
        """The page and the questions file must agree, so no question can disappear."""
        questions = load_questions(text)
        if not questions:
            self.error("questions", "The questions file has no Status table.")
        comments = re.findall(r"ENG-QUESTION(?:\s+(Q\d+))?\s*:", self.raw)
        for found in comments:
            if not found:
                self.error("questions", "An ENG-QUESTION comment has no ID, such as Q1.")
            elif found not in questions:
                self.error("questions", f"{found} is in the page but not in the Status table.")
        for name, (blocks, status, answer) in questions.items():
            if blocks not in ("Yes", "No") or status not in ("Open", "Answered"):
                self.error("questions", f"{name}: use Yes or No, and Open or Answered.")
            elif status == "Open" and blocks == "Yes" and name not in comments:
                self.error("questions", f"{name} is open, but its comment is missing from the page.")
            elif status == "Answered" and answer in ("", "-"):
                self.error("questions", f"{name} is marked Answered, but has no answer and source.")
            elif status == "Answered" and name in comments:
                self.error("questions", f"{name} is answered. Update the page, and remove its comment.")

    def publishable(self, questions, gaps):
        if questions is None:
            self.error("publish", "--questions is required with --publish.")
        else:
            still_open = [name for name, (blocks, status, _) in load_questions(questions).items()
                          if blocks != "No" and status != "Answered"]
            if still_open:
                self.error("publish", "Blocking questions are still open: " + ", ".join(still_open) + ".")
        if gaps:
            self.error("publish", f"{len(gaps)} input gap(s) are unresolved. Add the facts to the "
                                  "configuration or the notes.")
        count = self.raw.count("ENG-QUESTION")
        if count:
            self.error("publish", f"{count} ENG-QUESTION comment(s) are still open.")
        if re.search(r"\bTBC\b", self.text):
            self.error("publish", "The page still has TBC values.")


def main():
    parser = argparse.ArgumentParser(description="Check a drafted Hevo Source page against its inputs.")
    parser.add_argument("--config", required=True)
    parser.add_argument("--notes")
    parser.add_argument("--draft")
    parser.add_argument("--questions", help="the questions file, with its Status table")
    parser.add_argument("--baseline", help="the previous configuration of the same connector")
    parser.add_argument("--check-input", action="store_true", help="check only the configuration")
    parser.add_argument("--publish", action="store_true", help="also reject open questions and TBC values")
    args = parser.parse_args()
    if not args.check_input and not args.draft:
        parser.error("--draft is required unless you use --check-input")

    try:
        config = load_config(args.config)
        baseline = load_config(args.baseline) if args.baseline else None
        if baseline and baseline["connector"] != config["connector"]:
            raise InputError("--baseline is for a different connector.")
        notes = Path(args.notes).read_text(encoding="utf-8") if args.notes else ""
        questions = Path(args.questions).read_text(encoding="utf-8") if args.questions else None
        draft = Path(args.draft).read_text(encoding="utf-8") if args.draft else ""
    except (InputError, OSError) as err:
        print(f"INPUT REJECTED: {err}")
        return 2

    gaps = find_gaps(config, Path(args.config).read_text(encoding="utf-8"), notes)
    for gap in gaps:
        print(f"GAP    {gap}")
    changes = compare(baseline, config) if baseline else []
    for change in changes:
        print(change)
    if args.check_input:
        print(f"INPUT OK: {len(gaps)} gap(s) and {len(changes)} change(s) to raise with engineering.")
        return 0

    errors = Checker(config, notes, draft).run(args.publish, questions, gaps)
    for check, message in errors:
        print(f"ERROR  [{check}] {message}")
    mode = "publish" if args.publish else "draft"
    print(f"{'FAIL' if errors else 'PASS'} ({mode} mode): {len(errors)} error(s), {len(gaps)} input gap(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
