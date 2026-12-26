"""Print index.html to visual-feature-examples.pdf with every clip of the page inside the PDF itself.

Chrome prints a copy of the page in which each audio player is a blue "Tap to play" box that links to its wav
file.  Each of those links is then turned into a Sound annotation that holds the clip's samples, so a PDF reader
that plays Sound annotations (PDF Expert on iOS does) plays the clip from the PDF, with no network.  A clip the
page plays twice is stored once.

Run from this folder, with the folder served (the links of the page are resolved against the address):
  python3 make_pdf_with_sound.py [--mono-44100] [--out file.pdf] <address of the served folder>
for example
  python3 make_pdf_with_sound.py http://localhost:9465

--mono-44100 stores every clip as one channel at 44,100 samples a second, the only form tested in PDF Expert so
far, in place of the clips as they are (two channels at 16,000).  Needs numpy and scipy only for that option.
"""
import glob
import html
import os
import re
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
MARK = "#pdf-sound-"
PLAYER = re.compile(r'<span>((?:(?!<span>).)*?)<audio controls preload="none" src="([^"]+)"></audio>', re.S)
STYLE = """
  .pdfsound { display: inline-block; padding: 3px 12px; border: 1px solid #2a5db0; border-radius: 3px; background: #dbe8ff;
              color: #000; text-decoration: none; font-size: 12px; }
  @media print { .listen { display: block; } }
"""
NOTE = ('<p class="note">In this PDF every blue box marked "Tap to play" holds the clip itself. A PDF reader that plays '
        'sound annotations plays it with no network.</p>')


def page_for_printing(page):
    """(the page with every player replaced by a link the PDF step can find, the label of each player in order)."""
    labels = []

    def box(m):
        labels.append(" ".join(html.unescape(re.sub(r"<[^>]+>", " ", m.group(1))).split()))
        return '<span>%s<a class="pdfsound" href="%s%s%d">Tap to play</a>' % (m.group(1), m.group(2), MARK, len(labels) - 1)

    out = PLAYER.sub(box, page)
    assert "<audio" not in out, "a player this script does not know how to print"
    assert out.count("</style>") == 1 and out.count('<h1 id="hearing">') == 1
    out = out.replace("</style>", STYLE + "</style>")
    head = out.index("</h1>", out.index('<h1 id="hearing">')) + len("</h1>")
    return out[:head] + "\n" + NOTE + out[head:], labels


def samples(path, mono_44100):
    """(sample rate, channels, the clip's 16-bit samples as the PDF format wants them: no header, high byte first)."""
    with wave.open(path) as w:
        rate, chans, n = w.getframerate(), w.getnchannels(), w.getnframes()
        assert w.getsampwidth() == 2, path
        raw = w.readframes(n)
    if mono_44100:
        import numpy as np
        from scipy import signal
        x = np.frombuffer(raw, "<i2").reshape(-1, chans).mean(1)
        x = signal.resample_poly(x, 441, rate // 100) if rate != 44100 else x
        return 44100, 1, np.clip(np.round(x), -32768, 32767).astype(">i2").tobytes()
    swapped = bytearray(raw)
    swapped[0::2], swapped[1::2] = raw[1::2], raw[0::2]
    return rate, chans, bytes(swapped)


def pdf_text(s):
    return "(%s)" % s.encode("ascii", "replace").decode().replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def with_sound(pdf, labels, mono_44100=False):
    """The PDF with each marked link made a Sound annotation, written as an update at the end of the file."""
    start = int(re.search(rb"startxref\s+(\d+)\s+%%EOF\s*$", pdf).group(1))
    trailer = re.search(rb"trailer\s*<<(.*?)>>\s*startxref\s+\d+\s+%%EOF\s*$", pdf, re.S).group(1)
    size = int(re.search(rb"/Size (\d+)", trailer).group(1))
    keep = b" ".join(re.findall(rb"/(?:Root|Info) \d+ 0 R", trailer))
    page_of = {}
    for m in re.finditer(rb"(\d+) 0 obj\n<</Type /Page\n.*?endobj", pdf, re.S):
        annots = re.search(rb"/Annots \[([^\]]*)\]", m.group(0))
        for a in re.findall(rb"(\d+) 0 R", annots.group(1)) if annots else []:
            page_of[int(a)] = int(m.group(1))
    new, streams, nxt, count = {}, {}, size, 0
    for m in re.finditer(rb"(\d+) 0 obj\n<</Type /Annot\n/Subtype /Link\n(.*?)>>\nendobj", pdf, re.S):
        uri = re.search(rb"/URI \(([^)]*)\)", m.group(2))
        if not uri or MARK.encode() not in uri.group(1):
            continue
        num = int(m.group(1))
        url, index = uri.group(1).decode().split(MARK)
        path = os.path.join(HERE, "snd", os.path.basename(url))
        rect = re.search(rb"/Rect \[([^\]]*)\]", m.group(2)).group(1)
        x0, y0, x1, y1 = (float(v) for v in rect.split())
        if path not in streams:
            rate, chans, data = samples(path, mono_44100)
            streams[path] = nxt
            new[nxt] = b"<</Type /Sound /R %d /C %d /B 16 /E /Signed /Length %d>>\nstream\n%s\nendstream" % (rate, chans, len(data), data)
            nxt += 1
        new[nxt] = b"<</Type /XObject /Subtype /Form /BBox [0 0 %.2f %.2f] /Length 0>>\nstream\n\nendstream" % (x1 - x0, y1 - y0)
        new[num] = (b"<</Type /Annot /Subtype /Sound /Rect [%s] /P %d 0 R /F 4 /Name /Speaker /Sound %d 0 R /Contents %s /AP <</N %d 0 R>>>>"
                    % (rect, page_of[num], streams[path], pdf_text(labels[int(index)]).encode(), nxt))
        nxt += 1
        count += 1
    out = bytearray(pdf if pdf.endswith(b"\n") else pdf + b"\n")
    xref = []
    for num in sorted(new):
        xref.append(b"%d 1\n%010d 00000 n \n" % (num, len(out)))
        out += b"%d 0 obj\n%s\nendobj\n" % (num, new[num])
    at = len(out)
    out += b"xref\n" + b"".join(xref) + b"trailer\n<</Size %d %s /Prev %d>>\nstartxref\n%d\n%%%%EOF\n" % (nxt, keep, start, at)
    return bytes(out), count, len(streams)


def check(pdf, players, files):
    """Fails if the update at the end of the file does not point at its objects or a clip did not go in."""
    at = int(re.search(rb"startxref\n(\d+)\n%%EOF\n$", pdf).group(1))
    assert pdf[at:at + 5] == b"xref\n"
    rows = re.findall(rb"(\d+) 1\n(\d{10}) 00000 n \n", pdf[at:])
    for num, off in rows:
        assert pdf[int(off):].startswith(b"%d 0 obj\n" % int(num)), num
    tail = pdf[int(rows[0][1]):] if rows else b""
    assert tail.count(b"/Subtype /Sound ") == players and tail.count(b"/Type /Sound ") == files
    assert len(rows) == 2 * players + files


if __name__ == "__main__":
    args = sys.argv[1:]
    mono = "--mono-44100" in args
    out_path = os.path.join(HERE, "visual-feature-examples.pdf")
    if "--out" in args:
        out_path = os.path.abspath(args[args.index("--out") + 1])
        del args[args.index("--out"):args.index("--out") + 2]
    urls = [a for a in args if not a.startswith("--")]
    if not urls:
        sys.exit(__doc__)
    base = urls[0].rstrip("/")
    page, labels = page_for_printing(open(os.path.join(HERE, "index.html"), encoding="utf-8").read())
    copy = os.path.join(HERE, "index-for-pdf.html")
    chrome = sorted(glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell")),
                    key=lambda p: int(re.search(r"shell-(\d+)", p).group(1)))[-1]
    try:
        open(copy, "w", encoding="utf-8").write(page)
        subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=" + out_path,
                        base + "/index-for-pdf.html"], check=True, stderr=subprocess.DEVNULL)
    finally:
        os.remove(copy)
    pdf, count, files = with_sound(open(out_path, "rb").read(), labels, mono)
    assert count == len(labels), "%d players on the page, %d found in the PDF" % (len(labels), count)
    check(pdf, count, files)
    open(out_path, "wb").write(pdf)
    print("%s: %d clips in %d players, %.1f MB" % (os.path.basename(out_path), files, count, len(pdf) / 1e6))
