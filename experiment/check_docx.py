# -*- coding: utf-8 -*-
"""Check output/report.docx. Usage: python experiment/check_docx.py output/report.docx
Every line must be PASS before Stage 3 is finished."""
import os
import re
import sys

from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

from draft_io import SECTIONS, console, model_sections, norm, parse_blocks, read


def main():
    console()
    path = sys.argv[1]
    doc = Document(path)
    body = doc.element.body
    res = []

    def ok(name, cond, detail=""):
        res.append((name, bool(cond), detail))

    s = doc.sections[0]
    ok("US Letter portrait", abs(s.page_width.pt - 612) < 3 and abs(s.page_height.pt - 792) < 3)
    ok("top and bottom margin 10 mm", all(abs(v.mm - 10) < 0.5 for v in (s.top_margin, s.bottom_margin)),
       "%.1f / %.1f mm" % (s.top_margin.mm, s.bottom_margin.mm))
    paras = [Paragraph(e, doc) for e in body.iter(qn("w:p"))]
    ok("12 pictures", len(list(body.iter(qn("w:drawing")))) == 12)
    ok("8 tables", len(doc.tables) == 8, str(len(doc.tables)))
    sizes = set(r.font.size.pt for t in doc.tables for row in t.rows for c in row.cells
                for p in c.paragraphs for r in p.runs if r.font.size)
    ok("table text 8 pt", sizes == {8.0}, str(sorted(sizes)))
    text = [norm(p.text) for p in paras]
    joined = " ".join(text)
    ok("no markup left", not re.search(r"\[\[|\*\*|<!--|^#", joined))
    caps = [int(m.group(1)) for t in text for m in [re.match(r"그림 (\d+)\.", t)] if m]
    ok("figure captions 1..12 in order", caps == list(range(1, 13)), str(caps))
    refs = [t for t in text if re.match(r"\[\d{1,2}\] ", t)]
    ok("25 references", len(refs) == 25, str(len(refs)))
    want_heads = [t.lstrip("# ") for n, b in sorted(model_sections().items()) for k, t in b if k in ("h1", "h2", "h3")]
    heads = [norm(p.text) for p in doc.paragraphs if p.style.name.startswith("Heading")]
    missing = [h for h in want_heads if norm(h) not in heads]
    ok("all headings are Word headings", not missing, "; ".join(missing[:3]))
    folder = os.path.join(os.path.dirname(path) or ".", "draft_v2")
    have = [os.path.join(folder, n) for n in SECTIONS if os.path.exists(os.path.join(folder, n))]
    ok("all 22 section files of draft_v2 are there", len(have) == len(SECTIONS), str(len(have)))
    lost = []
    for f in have:     # the section files are what was checked; the joined draft_v2.md is not trusted
        for k, t in parse_blocks(read(f)):
            if k in ("p", "dash", "indent", "formula"):
                plain = norm(re.sub(r"\*\*|^[>^] ", "", t))
                if plain not in text:
                    lost.append(plain[:30])
    ok("every paragraph of the last draft is in the document", not lost, "; ".join(lost[:3]))
    for n, c, d in res:
        print("%s %s  %s" % ("PASS" if c else "FAIL", n, "" if c else d))
    print("layout: %d/%d pass" % (sum(c for _, c, _ in res), len(res)))


if __name__ == "__main__":
    main()
