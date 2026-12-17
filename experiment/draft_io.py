# -*- coding: utf-8 -*-
"""Shared reading helpers for the report tools (draft folders, model draft, numbers, names). Python 3.6+."""
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL = os.path.join(ROOT, "skill", "answer_key", "model_ko", "model_draft.md")
KEY = os.path.join(ROOT, "skill", "answer_key")
SECTIONS = ["%02d.md" % i for i in range(22)]
PROSE = ("p", "dash", "indent", "formula")
HEADS = ("h1", "h2", "h3")


def console():
    """a Korean (cp949) console must never crash a tool while it prints a refusal"""
    if (getattr(sys.stdout, "encoding", "") or "").lower().replace("-", "") != "utf8":
        sys._kept = sys.stdout
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace", line_buffering=True)


def read(path):
    return io.open(path, encoding="utf-8-sig").read().replace("\r\n", "\n")


def kind_of(line):
    for prefix, kind in (("#### ", "h3"), ("### ", "h2"), ("## ", "h1"), ("- ", "dash"), ("> ", "indent"), ("^ ", "formula")):
        if line.startswith(prefix):
            return kind
    m = re.match(r"^\[\[(FIGURE|TABLE) (\d+)\]\]$", line)
    if m:
        return "fig" if m.group(1) == "FIGURE" else "table"
    return "p"


def parse_blocks(text):
    """[(kind, text), ...] in order. A heading, marker, '- ', '> ' or '^ ' line is always its own block;
    other lines up to a blank line are one paragraph. <!-- comments --> are not text."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    out, buf = [], []

    def flush():
        if buf:
            out.append(("p", " ".join(buf)))
            del buf[:]
    for raw in text.split("\n"):
        s = raw.strip()
        if not s:
            flush()
            continue
        k = kind_of(s)
        if k == "p":
            buf.append(s)
        else:
            flush()
            out.append((k, s))
    flush()
    return out


def model_sections():
    parts = re.split(r"<!-- 파일 (\d\d\.md) -->", read(MODEL))
    return dict((parts[i], parse_blocks(parts[i + 1])) for i in range(1, len(parts), 2))


def draft_sections(folder):
    out = {}
    for name in SECTIONS:
        p = os.path.join(folder, name)
        if os.path.exists(p):
            out[name] = parse_blocks(read(p))
    return out


def prose(blocks):
    return "\n".join(t for k, t in blocks if k in PROSE)


def norm(s):
    s = s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    return " ".join(s.split())


def strip_citations(s):
    return re.sub(r"\[\d{1,2}(?:\s*,\s*\d{1,2})*\]", " ", s)


def citations(s):
    out = []
    for m in re.findall(r"\[(\d{1,2}(?:\s*,\s*\d{1,2})*)\]", s):
        out += [int(x) for x in m.split(",")]
    return sorted(set(out))


def numbers(s):
    """every number written with digits, as written (commas kept, sign and unit left out)"""
    return [n.rstrip(",") for n in re.findall(r"\d[\d,]*(?:\.\d+)?", strip_citations(s))]


def names(s):
    """latin words that carry meaning: database, model, gene, drug and metric names"""
    out = []
    for n in re.findall(r"[A-Za-z][A-Za-z0-9\-]*[A-Za-z0-9]|[A-Z]", strip_citations(s)):
        if len(n) >= 2 and (n != n.lower() or len(n) >= 4) and n not in out:
            out.append(n)
    return out


def sentences(s):
    s = re.sub(r"(?<=[.!?]) +|(?<=다\.)(?=[가-힣])", "\n", s)
    return [x.strip() for x in s.split("\n") if x.strip()]
