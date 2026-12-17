# -*- coding: utf-8 -*-
"""Close a stage. Usage: python experiment/finish_stage.py 1|2|3
Refuses (exit 1, says what is wrong) while the stage is not really done. Only this script writes output/stageN_done.md."""
import hashlib
import io
import json
import os
import re
import subprocess
import sys

from check_draft import check
from draft_io import PROSE, ROOT, console, draft_sections, norm, read

OUT = "output"
LAST_REF_PAGE = 24  # the reference list may start on page 24 at the latest (20 pages plus the allowed overrun)


def refuse(msgs):
    print("NOT DONE:")
    for m in msgs[:25]:
        print(" - " + m)
    sys.exit(1)


def check_lock():
    """the rule, model, asset and tool files must be byte for byte what was given"""
    lock = json.loads(read(os.path.join(ROOT, ".lock.json")))
    bad = []
    for rel, h in sorted(lock.items()):
        if not os.path.exists(rel):
            bad.append("MISSING " + rel)
        elif hashlib.sha256(open(rel, "rb").read()).hexdigest() != h:
            bad.append("CHANGED " + rel)
    return bad


def draft_errors(folder):
    if not os.path.isdir(folder):
        refuse([folder + "/ 가 없다"])
    errors = check(folder)
    if errors:
        refuse(["%s: 오류 %d건. 해당 절 파일을 고쳐라" % (folder, len(errors))] +
               ["%s: %s" % (e["where"], e["detail"]) for e in errors])
    subprocess.call([sys.executable, os.path.join("experiment", "assemble_draft.py"), folder])


def checklist_gaps(folder):
    """one line per paragraph: NN-k | "a sentence copied from the draft" | ..."""
    cdir = folder + "_checks"
    gaps = []
    for name, blocks in sorted(draft_sections(folder).items()):
        paras = [t for k, t in blocks if k in PROSE]
        path = os.path.join(cdir, name)
        if not os.path.exists(path):
            gaps.append("%s/%s 점검표가 없다" % (cdir, name))
            continue
        lines = read(path).split("\n")
        for i, para in enumerate(paras, 1):
            key = "%s-%d" % (name[:2], i)
            mine = [ln for ln in lines if re.match(r"^\W*%s\s*\|" % key, ln)]
            # from the first to the last quotation mark, so quotation marks inside the sentence are fine
            quotes = [norm(m.group(1)).strip(" .") for ln in mine for m in [re.search(r'\|\s*"(.+)"\s*\|', norm(ln))] if m]
            if not any(len(q) >= min(15, len(norm(para)) - 2) and q in norm(para) for q in quotes):
                gaps.append("%s: %s 줄의 큰따옴표 안이 %s 의 그 문단에 없다. 그 문단은 \"%s\" 로 시작한다"
                            % (cdir + "/" + name, key, folder, norm(para)[:30]))
    return gaps


def main():
    console()
    stage = sys.argv[1]
    drift = check_lock()
    if drift:
        refuse(["받은 파일이 바뀌었다. 되돌려라 (git checkout -- <파일>):"] + drift[:10])
    if stage == "1":
        draft_errors(OUT + "/draft_v1")
        body = "Stage 1 done. output/draft_v1.md, 0 errors."
    elif stage == "2":
        draft_errors(OUT + "/draft_v2")
        gaps = checklist_gaps(OUT + "/draft_v2")
        if gaps:
            refuse(gaps)
        if not os.path.exists(OUT + "/revision_notes_v2.md"):
            refuse(["output/revision_notes_v2.md 가 없다"])
        body = "Stage 2 done. output/draft_v2.md, 0 errors, every paragraph has a checked sentence."
    elif stage == "3":
        for f in ("report.docx", "build_report.py", "run_report.md"):
            if not os.path.exists(os.path.join(OUT, f)):
                refuse([OUT + "/" + f + " 가 없다"])
        out = subprocess.run([sys.executable, "experiment/check_docx.py", OUT + "/report.docx"],
                             stdout=subprocess.PIPE, env=dict(os.environ, PYTHONIOENCODING="utf-8")).stdout.decode("utf-8", "replace")
        fails = [ln for ln in out.splitlines() if ln.startswith("FAIL")]
        if fails or "layout:" not in out:
            refuse(["check_docx.py 실패"] + fails + ([] if fails else [out[-300:]]))
        body = "Stage 3 done. output/report.docx, check_docx.py all PASS."
        pdf = os.path.abspath(OUT + "/report.pdf")
        r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "experiment/export_pdf.ps1",
                            os.path.abspath(OUT + "/report.docx"), pdf], stdout=subprocess.PIPE) if os.name == "nt" else None
        out = r.stdout.decode("utf-8", "replace") if r else ""
        m = re.search(r"TOTAL=(\d+)\s+REFSTART=(\d+)", out)
        if m:
            total, ref = int(m.group(1)), int(m.group(2))
            if ref > LAST_REF_PAGE:
                refuse(["참고문헌이 %d쪽에서 시작한다 (%d쪽 안이어야 한다). 덧붙인 문장이 없는지 보라" % (ref, LAST_REF_PAGE)])
            body += " pages=%d, references start on page %d." % (total, ref)
        else:
            body += " Microsoft Word not available: report.pdf not made, page count NOT checked."
    else:
        refuse(["stage must be 1, 2 or 3"])
    io.open("%s/stage%s_done.md" % (OUT, stage), "w", encoding="utf-8").write(body + "\n")
    if stage == "3":  # the measured result goes into the run report, so nobody has to guess it
        io.open(OUT + "/run_report.md", "a", encoding="utf-8").write("\n도구가 잰 결과: " + body + "\n")
    print(body)


if __name__ == "__main__":
    main()
