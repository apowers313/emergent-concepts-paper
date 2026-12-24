"""Write tmp/working-copy/author-messages.md: every message the author typed.

  python3 tools/working-copy/refresh_messages.py

Reads the archived session transcripts in .claudehistory/*.jsonl and the live
transcripts of this project (the archive is only synced when a turn ends, so
the newest messages are only in the live files).  One block per message:
  ## [timestamp] session XXXXXXXX line N
  AUTHOR: ...
check_wip.py uses this file to verify that every quote attributed to the
author in emergent-concepts-wip.tex is verbatim in a message of that date.
"""
import glob
import json
import os

ROOT = "/home/apowers/Projects/emergent-concepts-paper"
LIVE = os.path.expanduser("~/.claude/projects/-home-apowers-Projects-emergent-concepts-paper")
OUT = os.path.join(ROOT, "tmp", "working-copy", "author-messages.md")
SKIP_PREFIX = (
    "<task-notification", "[SYSTEM NOTIFICATION", "Another Claude session sent",
    "<command-name>", "<local-command-stdout>", "<local-command-stderr>",
    "This session is being continued from a previous conversation",
    "Caveat: The messages below", "[Request interrupted", "<bash-input>",
    "<bash-stdout>", "<user-prompt-submit-hook>", "Base directory for this skill",
)


def text_of(content):
    if isinstance(content, str):
        return content, False
    parts, tool = [], False
    for p in content or []:
        if not isinstance(p, dict):
            continue
        if p.get("type") == "text":
            parts.append(p.get("text", ""))
        elif p.get("type") == "tool_result":
            tool = True
    return "\n".join(parts), tool


def clean(t):
    # drop harness reminders and agent messages embedded in a user turn
    for open_tag, close_tag in (("<system-reminder", "</system-reminder>"), ("<agent-message", "</agent-message>")):
        while open_tag in t and close_tag in t[t.index(open_tag):]:
            a = t.index(open_tag)
            t = t[:a] + t[t.index(close_tag, a) + len(close_tag):]
    return t.strip()


def main():
    rows = {}
    files = glob.glob(os.path.join(ROOT, ".claudehistory", "*.jsonl")) + glob.glob(os.path.join(LIVE, "*.jsonl"))
    for path in files:
        sid = os.path.basename(path)[:8]
        with open(path, errors="replace") as fh:
            for n, line in enumerate(fh, 1):
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if d.get("isSidechain") or d.get("type") != "user" or d.get("isMeta"):
                    continue
                t, tool = text_of((d.get("message") or {}).get("content"))
                t = clean(t)
                if tool or not t or t.startswith(SKIP_PREFIX):
                    continue
                rows[(d.get("timestamp", "?"), sid)] = (n, t)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as out:
        for (ts, sid), (n, t) in sorted(rows.items()):
            out.write("## [%s] session %s line %d\nAUTHOR: %s\n\n" % (ts, sid, n, t))
    print("%d author messages from %d transcripts -> %s" % (len(rows), len(files), OUT))


if __name__ == "__main__":
    main()
