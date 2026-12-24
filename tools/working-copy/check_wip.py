"""Mechanical checks on emergent-concepts-wip.tex (the working copy of the paper).

  python3 tools/working-copy/check_wip.py [FILE=emergent-concepts-wip.tex] [--no-compile]

Prints one block per check and a last line "N checks failed".  The checks:
  ascii        plain ASCII only
  outline      every \\section / \\subsection / \\paragraph of the paper is present,
               in the paper's order; additions only in the appendices
  quotes       every quote attributed to the author (\\dec, \\expt, \\also,
               decblock, exptblock, and "# Decided DATE: ..." in pseudocode) is
               verbatim in a message the author typed on that date
  rulings      every \\ruling{N}{DATE} names a ruling of that date in the rulings file
  words        no word from the author's caught list; no variant spelling of a term
  terms        every term of tmp/wip/terms-final.json has an entry in the Terms appendix
  cites        every cite key exists in references.bib; none of the paper's is dropped
  refs         every \\ref has a \\label; none of the paper's labels is dropped
  balance      \\begin / \\end pair up
  figures      the paper's figures are all present
  math         every displayed formula of the paper is still present (listed, not failed)
  todos        the paper's open markers (\\hl) that are gone (listed, not failed)
  compile      tectonic builds a PDF
"""
import collections
import json
import os
import re
import subprocess
import sys
import time

ROOT = "/home/apowers/Projects/emergent-concepts-paper"
W = os.path.join(ROOT, "tools", "working-copy")
CACHE = os.path.join(ROOT, "tmp", "working-copy")
sys.path.insert(0, os.path.join(ROOT, ".claude", "hooks"))
PAPER = os.path.join(ROOT, "emergent-concepts.tex")
NEW_APPENDICES = ("Terms", "Experiment Status")
TEX_ESCAPES = [
    ("\\textasciitilde{}", "~"), ("\\textasciicircum{}", "^"), ("\\textbackslash{}", "\\"),
    ("\\textless{}", "<"), ("\\textgreater{}", ">"), ("\\ldots{}", "..."), ("\\ldots", "..."),
    ("\\dots", "..."), ("\\%", "%"), ("\\&", "&"), ("\\#", "#"), ("\\_", "_"), ("\\$", "$"),
]


def canon(s):
    """Text with LaTeX escapes undone and quote marks, braces, backslashes removed."""
    for a, b in TEX_ESCAPES:
        s = s.replace(a, b)
    s = re.sub(r"[`'\"{}\\]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def author_messages():
    """{date: canon(all author text of that date)} from the record of typed messages.
    The record is rebuilt from the session transcripts when it is missing or over an hour old."""
    name = os.path.join(CACHE, "author-messages.md")
    if not os.path.exists(name) or time.time() - os.path.getmtime(name) > 3600:
        subprocess.run([sys.executable, os.path.join(W, "refresh_messages.py")], check=True)
    out, cur = collections.defaultdict(str), None
    for line in open(name, errors="replace"):
        m = re.match(r"## \[(\d{4}-\d\d-\d\d)[^\]]*\] session", line)
        if m:
            cur = m.group(1)
        elif cur:
            out[cur] += " " + line
    return {d: canon(t) for d, t in out.items()}


def read_arg(text, i):
    """The {...} group starting at text[i] == '{'; returns (content, index after)."""
    depth, j = 0, i
    while j < len(text):
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[i + 1:j], j + 1
        j += 1
    return text[i + 1:], len(text)


def macro_args(text, pattern, n, spans=False):
    """Yield (position, [n args]) for each match of pattern followed by n {groups}.
    With spans=True the third item is the (start, end) of each group."""
    for m in re.finditer(pattern, text):
        i, args, where = m.end(), [], []
        for _ in range(n):
            while i < len(text) and text[i] in " \n\t":
                i += 1
            if i >= len(text) or text[i] != "{":
                break
            start = i
            a, i = read_arg(text, i)
            args.append(a)
            where.append((start, i))
        if len(args) == n:
            yield (m.start(), args, where) if spans else (m.start(), args)


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def outline(text):
    out = []
    for m in re.finditer(r"\\(section|subsection|subsubsection|paragraph)\*?\s*\{", text):
        title, _ = read_arg(text, m.end() - 1)
        out.append((m.group(1), re.sub(r"\s+", " ", title).strip(), m.start()))
    return out


def strip_quoted(text):
    """Blank out the author's quoted words (the quote argument of each macro) and comments."""
    cut = []
    for pat in (r"\\dec\b", r"\\expt\b", r"\\also\b", r"\\begin\{decblock\}", r"\\begin\{exptblock\}"):
        for _, _, where in macro_args(text, pat, 2, spans=True):
            cut.append(where[1])
    out, last = [], 0
    for a, b in sorted(cut):
        out.append(text[last:a])
        out.append(re.sub(r"[^\n]", " ", text[a:b]))
        last = b
    out.append(text[last:])
    return re.sub(r"(?m)(?<!\\)%.*$", "", "".join(out))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path = args[0] if args and os.path.isabs(args[0]) else os.path.join(ROOT, args[0] if args else "emergent-concepts-wip.tex")
    raw = open(path, errors="replace").read()
    # LaTeX comments blanked out (same length, so line numbers hold)
    text = re.sub(r"(?m)(?<!\\)%.*$", lambda m: " " * len(m.group(0)), raw)
    paper = open(PAPER, errors="replace").read()
    failed = []
    PART = "--part" in sys.argv
    PART_CHECKS = ("ascii", "quotes", "rulings", "words", "balance")

    def report(name, problems, fail=True):
        if PART and name not in PART_CHECKS:
            return
        print("\n[%s] %s" % (name, "ok" if not problems else "%d problem(s)" % len(problems)))
        for p in problems[:60]:
            print("   " + p)
        if len(problems) > 60:
            print("   ... %d more" % (len(problems) - 60))
        if problems and fail:
            failed.append(name)

    # ascii
    bad = [(line_of(raw, i), c) for i, c in enumerate(raw) if ord(c) > 127]
    report("ascii", ["line %d: U+%04X" % (l, ord(c)) for l, c in bad[:40]])

    # outline
    po, wo = outline(paper), outline(text)
    probs, k = [], 0
    for level, title, _ in po:
        while k < len(wo) and (wo[k][0], wo[k][1]) != (level, title):
            k += 1
        if k == len(wo):
            probs.append("missing or out of order: \\%s{%s}" % (level, title))
            k = 0
        else:
            k += 1
    paper_titles = collections.Counter((l, t) for l, t, _ in po)
    seen, current_section = collections.Counter(), ""
    for level, title, pos in wo:
        if level == "section":
            current_section = title
        seen[(level, title)] += 1
        if seen[(level, title)] > paper_titles[(level, title)]:
            in_new = current_section.startswith(NEW_APPENDICES) or current_section.startswith("Pseudocode")
            if not in_new:
                probs.append("line %d: added \\%s{%s} outside the appendices" % (line_of(text, pos), level, title))
    report("outline", probs)

    # quotes
    msgs = author_messages()
    probs, n_quotes = [], 0
    found = []
    for pat in (r"\\dec\b", r"\\expt\b", r"\\also\b", r"\\begin\{decblock\}", r"\\begin\{exptblock\}"):
        for pos, a in macro_args(text, pat, 2):
            found.append((pos, a[0], a[1]))
    for m in re.finditer(r'#\s*(?:Decided|Experiment only,?)\s+(\d{4}-\d\d-\d\d):\s*"([^"\n]*)"', text):
        found.append((m.start(), m.group(1), m.group(2)))
    for pos, date, quote in sorted(found):
        n_quotes += 1
        date = date.strip()
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", date):
            probs.append("line %d: bad date '%s'" % (line_of(text, pos), date[:30]))
            continue
        q = canon(quote)
        if len(q) < 8:
            probs.append("line %d: quote too short to check: '%s'" % (line_of(text, pos), q))
        elif q not in msgs.get(date, ""):
            where = [d for d, t in msgs.items() if q in t]
            probs.append("line %d: not in the author's messages of %s%s: \"%s\"" % (
                line_of(text, pos), date,
                " (found on %s)" % ", ".join(sorted(where)[:3]) if where else "", q[:110]))
        if re.search(r"(?<!\\)[%&#]", quote):
            probs.append("line %d: unescaped %% & or # inside a quote" % line_of(text, pos))
    print("\n%d quotes attributed to the author" % n_quotes)
    report("quotes", probs)

    # rulings
    rulings, date = {}, None
    for line in open(os.path.join(ROOT, "research", "author-rulings.md"), errors="replace"):
        m = re.match(r"## (\d{4}-\d\d-\d\d)", line)
        if m:
            date = m.group(1)
        m = re.match(r"(\d+)\. ", line)
        if m and date:
            rulings.setdefault(m.group(1), date)
    probs = []
    for pos, a in macro_args(text, r"\\ruling\b", 2):
        if rulings.get(a[0].strip()) != a[1].strip():
            probs.append("line %d: ruling %s is dated %s in the rulings file, not %s" % (
                line_of(text, pos), a[0], rulings.get(a[0].strip()), a[1]))
    report("rulings", probs)

    # words
    body = strip_quoted(text)
    probs = []
    try:
        from check_reply import caught_words
        caught = caught_words()
    except Exception:
        caught = {}
    for word, repl in caught.items():
        if word == "candidate":
            continue  # the paper's own phrase "candidate Concepts"; left to the reviewers
        for m in re.finditer(r"\b%ss?\b" % re.escape(word), body, flags=re.I):
            probs.append("line %d: '%s' (the paper's word is %s)" % (line_of(body, m.start()), m.group(0), repl))
    vpath = os.path.join(W, "variants.json")
    if os.path.exists(vpath):
        for variant, canonical in json.load(open(vpath)).items():
            for m in re.finditer(r"(?<![\w\\{])%s(?![\w}])" % re.escape(variant), body):
                probs.append("line %d: '%s' should be '%s'" % (line_of(body, m.start()), variant, canonical))
    report("words", probs)

    # worlds: the design text names no test world, not even to exclude one.
    # Author, 2026-12-23: "excluding NetHack should not include notes about excluding NetHack"
    design = body
    for pat in (r"\\expt\b",):
        for _, _, where in macro_args(text, pat, 3, spans=True):  # spans from text: body has the quotes blanked
            a, b = where[2]
            design = design[:a] + re.sub(r"[^\n]", " ", design[a:b]) + design[b:]
    design = re.sub(r"(?s)\\begin\{exptblock\}.*?\\end\{exptblock\}",
                    lambda m: re.sub(r"[^\n]", " ", m.group(0)), design)
    cut = design.find("\\section{Experiment Status}")
    if cut >= 0:
        design = design[:cut]
    report("worlds", ["line %d: '%s' (the design text names no test world)" % (line_of(design, m.start()), m.group(0))
                      for m in re.finditer(r"\b(NetHack|MiniGrid|NLE|glyphs?|dungeon)\b", design, flags=re.I)])

    # terms
    probs = []
    tpath = os.path.join(W, "terms-final.json")
    if os.path.exists(tpath):
        m = re.search(r"\\section\{Terms\}(.*?)(\\section\{|\\end\{document\})", text, flags=re.S)
        glossary = m.group(1) if m else ""
        entries = " | ".join(re.sub(r"\s+", " ", e).strip().lower() for e in re.findall(r"\\item\[((?:[^\[\]]|\[[^\]]*\])+)\]", glossary))
        for term in json.load(open(tpath)):
            if term.lower() not in entries:
                probs.append("no entry in the Terms appendix for '%s'" % term)
        if not m:
            probs.append("no \\section{Terms}")
    report("terms", probs)

    # cites
    bib = set(re.findall(r"@\w+\{([^,\s]+),", open(os.path.join(ROOT, "references.bib"), errors="replace").read()))
    keys = lambda t: set(k.strip() for g in re.findall(r"\\cite[pt]?\*?(?:\[[^\]]*\])*\{([^}]*)\}", t) for k in g.split(","))
    probs = ["cite key not in references.bib: %s" % k for k in sorted(keys(text) - bib)]
    probs += ["the paper cites %s; the working copy does not" % k for k in sorted(keys(paper) - keys(text))]
    report("cites", probs)

    # refs
    labels = lambda t: set(re.findall(r"\\label\{([^}]*)\}", t))
    refs = set(re.findall(r"\\(?:auto|eq|page)?ref\{([^}]*)\}", text))
    probs = ["\\ref{%s} has no \\label" % r for r in sorted(refs - labels(text))]
    probs += ["the paper's \\label{%s} is gone" % l for l in sorted(labels(paper) - labels(text))]
    report("refs", probs)

    # balance
    begins = collections.Counter(re.findall(r"\\begin\{(\w+\*?)\}", text))
    ends = collections.Counter(re.findall(r"\\end\{(\w+\*?)\}", text))
    report("balance", ["\\begin{%s} x%d but \\end x%d" % (e, begins[e], ends[e])
                       for e in sorted(set(begins) | set(ends)) if begins[e] != ends[e]])

    # figures
    plabels = [l for l in labels(paper) if l.startswith("fig:")]
    report("figures", ["figure %s is missing" % l for l in sorted(plabels) if l not in labels(text)]
           + (["the paper has %d tikz pictures, the working copy %d" % (
               paper.count("\\begin{tikzpicture}"), text.count("\\begin{tikzpicture}"))]
              if paper.count("\\begin{tikzpicture}") != text.count("\\begin{tikzpicture}") else []))

    # math (listed only)
    squash = lambda s: re.sub(r"\s+", "", s)
    wsq = squash(text)
    gone = [f for f in re.findall(r"\$\$(.*?)\$\$", paper, flags=re.S) if squash(f) not in wsq]
    report("math", ["formula of the paper not found unchanged: %s" % re.sub(r"\s+", " ", f)[:120] for f in gone], fail=False)

    # todos (listed only)
    ptodo = [a[0] for _, a in macro_args(paper, r"\\hl\b", 1)]
    ctext = canon(text)
    gone = [t for t in ptodo if canon(t)[:40] not in ctext]
    print("\nopen markers: the paper has %d, the working copy has %d" % (len(ptodo), len(list(macro_args(text, r"\\hl\b|\\open\b", 1)))))
    report("todos", ["open marker of the paper is gone: %s" % re.sub(r"\s+", " ", t)[:110] for t in gone], fail=False)

    # compile
    if "--no-compile" not in sys.argv and not PART:
        out = os.path.join(CACHE, "build")
        os.makedirs(out, exist_ok=True)
        env = dict(os.environ, PATH=os.path.expanduser("~/.local/bin") + ":" + os.environ["PATH"])
        r = subprocess.run([os.path.join(ROOT, "tmp", "tools", "tectonic", "tectonic"), "-Z", "shell-escape",
                            "--keep-logs", "--outdir", out, path], cwd=ROOT, env=env,
                           capture_output=True, text=True, timeout=900)
        lines = (r.stdout + r.stderr).splitlines()
        probs = [l[:200] for l in lines if l.startswith("error") or "Undefined control" in l
                 or "undefined" in l.lower() and "warning" in l.lower()]
        if r.returncode != 0:
            probs.append("tectonic exit %d: %s" % (r.returncode, " | ".join(lines[-4:])[:400]))
        report("compile", probs)
        pdf = os.path.join(out, os.path.basename(path).replace(".tex", ".pdf"))
        if os.path.exists(pdf):
            print("   PDF: %s (%d KB)" % (pdf, os.path.getsize(pdf) // 1024))

    print("\n%d checks failed%s" % (len(failed), ": " + ", ".join(failed) if failed else ""))


if __name__ == "__main__":
    main()
