#!/usr/bin/env python3
"""Stop hook: check Claude's final message against the mechanical parts of the
agreement in CLAUDE.md ("How we agree on what is built").

Claude Code runs this each time Claude finishes a turn, with the hook's JSON
on stdin.  If the message breaks a rule, this prints
{"decision": "block", "reason": ...}: Claude is told which rules it broke and
must write the message again.  The first version has already been shown; the
corrected one follows it.  At most one rewrite is forced per turn.  Every
refusal is appended to refusals.log beside this file, so drift is a number.
Any error in this script lets the message through.

Rules checked on every message:
  - no word from the "X -> Y" list under "## Terminology" in CLAUDE.md
  - no internal id (A8, R16, REQ-01), run id or code identifier outside backticks
  - plain ASCII only
Rules checked on a message that asks the author for something (it has an
"ACTION NEEDED:" line):
  - at most MAX_WORDS_WHEN_ASKING words of prose (tables and code not counted)
  - at most MAX_QUESTIONS_WHEN_ASKING question marks

Text inside backticks, code blocks, straight double quotes and "> " quote
lines is exempt from the word and id rules: a real identifier belongs in
backticks, and the author's own words may be quoted.

Self-check:  python3 .claude/hooks/check_reply.py --demo
"""
import datetime
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
# 400: the one asking message the author has called good (2026-12-22) was 363 words.
MAX_WORDS_WHEN_ASKING = 400
MAX_QUESTIONS_WHEN_ASKING = 1
# Real vocabulary that looks like an id (areas of cortex and hippocampus).
NOT_IDS = {"V1", "V2", "V3", "V4", "V5", "A1", "A2", "CA1", "CA2", "CA3"}

ID = re.compile(r"\b[A-Z]{1,3}-?\d{1,3}[a-z]?\b")
RUN_ID = re.compile(r"\b\d{12,}\b")
IDENTIFIER = re.compile(r"\b[A-Za-z]\w*_\w+\b")
ASKING = re.compile(r"^[\s>*_`-]*ACTION NEEDED:", re.M)
# labels the author had to ask the meaning of, 2026-12-23
LABEL = re.compile(r"^[\s>*_-]*(In the paper|Outside the paper)\s*:", re.M | re.I)


def caught_words():
    """{word: replacement} from the 'X -> Y' list under Terminology in CLAUDE.md."""
    out, inside = {}, False
    try:
        for line in open(os.path.join(ROOT, "CLAUDE.md"), errors="replace"):
            if line.startswith("## "):
                inside = line.strip() == "## Terminology"
            m = inside and re.match(r"\s+- ([A-Za-z][A-Za-z ]*?) -> (.+)", line)
            if m:
                out[m.group(1).strip().lower()] = m.group(2).strip()
    except OSError:
        pass
    return out


def strip_code(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", " ", text)


def strip_exempt(text):
    """Remove code, quoted speech and quote lines."""
    text = strip_code(text)
    text = re.sub(r"\]\([^)\s]*\)|https?://\S+", " ", text)  # link targets
    text = re.sub(r'"[^"\n]*"', " ", text)
    return "\n".join(l for l in text.split("\n") if not l.lstrip().startswith(">"))


def check(message):
    """List of (rule, detail) the message breaks; empty when it passes."""
    bad = []
    body = strip_exempt(message)

    for word, repl in caught_words().items():
        hits = re.findall(r"\b%ss?\b" % re.escape(word), body, flags=re.I)
        if hits:
            bad.append(("caught word", "'%s' used %d time(s); the paper's word is %s"
                        % (word, len(hits), repl)))

    ids = sorted({m for m in ID.findall(body) if m not in NOT_IDS} | set(RUN_ID.findall(body)))
    if ids:
        bad.append(("internal id", "%s -- say the fact in plain words, or put a real "
                    "identifier in backticks" % ", ".join(ids[:12])))

    names = sorted(set(IDENTIFIER.findall(body)))
    if names:
        bad.append(("code identifier", "%s -- name it at most once, in backticks, beside "
                    "the paper's term" % ", ".join(names[:12])))

    if LABEL.search(body):
        bad.append(("label in place of a sentence", "'In the paper:' / 'Outside the paper:' -- "
                    "say in a full sentence what the paper already says and what is new"))

    non_ascii = sorted({c for c in message if ord(c) > 127})
    if non_ascii:
        bad.append(("not ASCII", " ".join("U+%04X" % ord(c) for c in non_ascii[:12])))

    if ASKING.search(message):
        prose = "\n".join(l for l in strip_code(message).split("\n")
                          if not l.lstrip().startswith("|"))
        words = len(prose.split())
        if words > MAX_WORDS_WHEN_ASKING:
            bad.append(("too long to ask", "%d words in a message that asks the author for "
                        "something; the limit is %d" % (words, MAX_WORDS_WHEN_ASKING)))
        questions = body.count("?")
        if questions > MAX_QUESTIONS_WHEN_ASKING:
            bad.append(("more than one question", "%d question marks in a message that asks "
                        "the author for something; ask one thing" % questions))
    return bad


def last_message(data):
    """The final assistant text: from the hook input, else from the transcript."""
    msg = data.get("last_assistant_message") or ""
    path = data.get("transcript_path") or ""
    if msg or not os.path.isfile(path):
        return msg
    with open(path, errors="replace") as fh:
        for raw in reversed(fh.readlines()):
            if '"type":"assistant"' not in raw or '"type":"text"' not in raw:
                continue
            try:
                parts = json.loads(raw)["message"]["content"]
            except (ValueError, KeyError, TypeError):
                continue
            return "\n".join(p.get("text", "") for p in parts
                             if isinstance(p, dict) and p.get("type") == "text")
    return ""


def main():
    data = json.loads(sys.stdin.read() or "{}")
    with open(os.path.join(HERE, "last-run"), "w") as stamp:  # proof the hook is live
        stamp.write(datetime.datetime.now().isoformat(timespec="seconds") + "\n")
    bad = check(last_message(data))
    if not bad:
        return
    again = bool(data.get("stop_hook_active"))
    with open(os.path.join(HERE, "refusals.log"), "a") as log:
        log.write("%s\t%s\t%s\t%s\n" % (
            datetime.datetime.now().isoformat(timespec="seconds"),
            (data.get("session_id") or "")[:8],
            "still failing after rewrite" if again else "refused",
            "; ".join(rule for rule, _ in bad)))
    if again:
        return  # one forced rewrite per turn; never loop
    reason = ("The reply check (.claude/hooks/check_reply.py) refused your last message. "
              "It broke the agreement in CLAUDE.md, 'How we agree on what is built':\n"
              + "\n".join("- %s: %s" % b for b in bad)
              + "\nWrite the message again, complete and corrected, so the author can read "
              "the new one alone. Do not mention this check in it.")
    print(json.dumps({"decision": "block", "reason": reason}))


def demo():
    rules = lambda text: [rule for rule, _ in check(text)]
    assert rules("The relationship predicts Delta -1 for Distance.") == []
    assert rules("Each arm ran 5,000 ticks.") == ["caught word"]
    assert rules("knitwork's `arm` is an experiment. You wrote \"arm\".") == []
    assert rules("Finding A8 and run 20261222190425 show it.") == ["internal id"]
    assert rules("The count p_stay fell.") == ["code identifier"]
    assert rules("The count `p_stay` fell. V1 responds first.") == []
    assert rules("It fell %s a lot." % chr(0x2014)) == ["not ASCII"]
    long_ask = "word " * 500 + "\nIs it A? Or is it B?\nACTION NEEDED: choose"
    assert rules(long_ask) == ["too long to ask", "more than one question"]
    assert rules("word " * 500 + "Is it A? Or is it B?") == []
    assert rules("See [the paper](https://x.org/S0956797620939942).") == []
    assert rules("Distance is 2. What does it feed?\nACTION NEEDED: answer the question") == []
    assert rules("It is 2.\n\nOutside the paper: none") == ["label in place of a sentence"]
    assert rules("In the paper: yes (line 221)") == ["label in place of a sentence"]
    assert rules("You asked what \"Outside the paper: only that\" meant. The paper does not say this.") == []
    print("demo ok; caught words read from CLAUDE.md:", ", ".join(caught_words()) or "none")


if __name__ == "__main__":
    try:
        demo() if "--demo" in sys.argv else main()
    except AssertionError:
        raise
    except Exception as exc:  # a broken check must never block a reply
        sys.stderr.write("check_reply.py error: %r\n" % (exc,))
