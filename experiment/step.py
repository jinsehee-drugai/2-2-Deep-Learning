# -*- coding: utf-8 -*-
"""The one command of this task. Run it, do what it prints, run it again, until it prints ALL DONE.

    python experiment/step.py

The computer may not have the packages this needs: it then makes .venv inside the repository,
installs requirements.txt there and goes on with that Python.

It hands out one section at a time, checks what you wrote, closes the three stages and measures the pages.
It writes output/stageN_done.md and output/run_report.md itself."""
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys

from check_draft import check, copied, required_words, word_problems
from draft_io import PROSE, ROOT, SECTIONS, console, draft_sections, model_sections, norm, parse_blocks, read

OUT = "output"
V1, V2, CHECKS = OUT + "/draft_v1", OUT + "/draft_v2", OUT + "/draft_v2_checks"
STATE = OUT + "/.state.json"
TARGET_REF_PAGE = 25  # 20 pages plus the allowed overrun, references excluded. Reported only: the writer has no fair way to change it
TRIES = 3           # after this many refusals the copy check lets a paragraph pass, so the run can never loop
MODEL = model_sections()
WORDS = required_words()
PY = "python"       # how the printed messages say Python is run; main() changes it when `python` does not work
VENV = os.path.join(ROOT, ".venv")
VENV_PY = os.path.join(VENV, "Scripts", "python.exe") if os.name == "nt" else os.path.join(VENV, "bin", "python")


def runs(command):
    try:
        return subprocess.call(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) == 0
    except OSError:
        return False


def prepare_python():
    """Go on with a Python that has the packages. When this one lacks them, or `python` is not a
    working command (so the next call could not be named), use the repository's own .venv."""
    global PY
    in_venv = os.path.normcase(os.path.realpath(sys.prefix)) == os.path.normcase(os.path.realpath(VENV))
    found = shutil.which("python")     # not ["python", ...]: Windows would also look beside the running python.exe
    by_name = bool(found) and runs([found, "-c", "pass"])
    if not by_name:
        PY = "./.venv/Scripts/python.exe" if os.name == "nt" else "./.venv/bin/python"
    needs = "import docx, lxml.etree"
    if in_venv or (by_name and runs([sys.executable, "-c", needs])):
        return
    if not runs([VENV_PY, "-c", needs]):
        print("필요한 꾸러미를 저장소 안 .venv 에 설치한다 (처음 한 번, 1~2분).", flush=True)
        if not runs([VENV_PY, "-c", "pass"]):
            subprocess.check_call([sys.executable, "-m", "venv", VENV])
        if subprocess.call([VENV_PY, "-m", "pip", "install", "--quiet", "--disable-pip-version-check",
                            "-r", os.path.join(ROOT, "requirements.txt")]):
            sys.exit("꾸러미 설치에 실패했다. 인터넷 연결을 확인하고 이 명령을 다시 실행한다.")
    sys.exit(subprocess.call([VENV_PY, os.path.join(ROOT, "experiment", "step.py")]))


def write(path, text):
    io.open(path, "w", encoding="utf-8", newline="\n").write(text)


def load():
    if os.path.exists(STATE):
        return json.loads(read(STATE))
    return {"refused": {}, "reviewed": [], "unchecked": []}


def check_lock():
    """the rule, model, asset and tool files must be byte for byte what was given"""
    bad = []
    for rel, h in sorted(json.loads(read(os.path.join(ROOT, ".lock.json"))).items()):
        if not os.path.exists(rel):
            bad.append("MISSING " + rel)
        elif hashlib.sha256(open(rel, "rb").read()).hexdigest() != h:
            bad.append("CHANGED " + rel)
    return bad


def ask(state, lines):
    """print the next thing to do and stop"""
    write(STATE, json.dumps(state, ensure_ascii=False, indent=1))
    print("\n".join(lines))
    print("\n다음 행동: 아무 말 없이 바로 write 도구를 불러 위의 일을 하고, 이어서 `%s experiment/step.py` 를 실행한다." % PY)
    print("아직 끝나지 않았다. '작성합니다' 같은 말만 하고 끝내면 실패다. 설명이나 요약을 쓰고 멈춰도 실패다.")
    sys.exit(0)


def waived(state):
    return set(k for k, c in state["refused"].items() if c >= TRIES)


def numbered(name, blocks):
    out, k = [], 0
    for kind, t in blocks:
        if kind in PROSE:
            k += 1
            out.append("[%s-%d] %s" % (name[:2], k, t))
        else:
            out.append(t)
    return out


RULES = [
    "쓰는 법:",
    "- 문단 길이는 모범 문단과 비슷하게 쓴다. 문단을 합치거나 나누지 않는다.",
    "- 블록 순서는 모범과 같게. 제목 줄과 [[FIGURE n]] · [[TABLE n]] 줄은 글자 그대로. 블록 사이는 빈 줄.",
    "- **모범 문장을 그대로 쓰면 거절된다.** 문장마다 낱말과 짜임을 바꿔 네 말로 쓴다. '- ', '> ', '^ ' 줄은 그대로 써도 된다.",
    "  예) 모범: \"약은 대개 특정 단백질에 달라붙어 그 기능을 바꾼다.\"  →  네 문장: \"대부분의 약은 정해진 단백질과 결합해 그것이 하는 일을 바꾼다.\"",
    "- 숫자·영문 이름·인용 [n]·**굵은 표시**는 그대로. 높다/낮다, 있다/없다, 않다/못하다 같은 말은 빼거나 뒤집지 않는다. 말투는 '~다'.",
    "- 아래의 [00-1] 같은 번호는 파일에 쓰지 않는다. 모범에 없는 설명·요약·주장·한계를 더하지 않는다.",
    "- 기호(− ~ → · ≥ ≤ Å² ρ)와 숫자의 쉼표를 그대로. 용어는 모범의 말을 그대로(혈액독성, 도킹 점수, CNN 친화도, 결합 효율, 골격, 약리구조, 출발 구조, 생성물, 본 흐름, 관문).",
]


def words_note(name):
    """the key words to show under the model paragraphs of one section"""
    lines = ["[%s-%d] %s" % (name[:2], k, ", ".join(" 또는 ".join(g) for g in groups))
             for (f, k), groups in sorted(WORDS.items()) if f == name]
    return (["", "꼭 들어갈 낱말 (번호가 같은 문단 안에 있어야 한다):"] + lines) if lines else []


def refuse_section(state, name, folder, errors):
    lines = ["%s/%s 를 고쳐야 한다 (%d건):" % (folder, name, len(errors))]
    lines += [" - %s: %s" % (e["where"], e["detail"]) for e in errors[:8]]
    for where in sorted(set(e["where"] for e in errors if "문단" in e["where"])):
        state["refused"][where] = state["refused"].get(where, 0) + 1
    stuck = [w for w in waived(state) if w.startswith(name) and any(e["where"] == w for e in errors)]
    if stuck:
        lines.append("여러 번 걸린 문단(%s)은 걸린 그 문장만 모범 문장을 가져다 쓰면 된다." % ", ".join(sorted(stuck)))
    lines += ["", "모범 (%s):" % name] + numbered(name, MODEL[name]) + words_note(name) + [""] + RULES
    lines += ["", "%s/%s 파일 전체를 write 도구로 다시 쓴다." % (folder, name)]
    ask(state, lines)


def stage1(state):
    if os.path.exists(OUT + "/stage1_done.md"):
        return
    for i, name in enumerate(SECTIONS):
        head = "단계 1 (초안) %d/%d" % (i + 1, len(SECTIONS))
        if not os.path.exists(os.path.join(V1, name)):
            ask(state, [head + ": write 도구로 %s/%s 를 새로 쓴다." % (V1, name), "", "모범 (%s):" % name]
                + numbered(name, MODEL[name]) + words_note(name) + [""] + RULES)
        errors = check(V1, name, waive=waived(state))
        if errors:
            refuse_section(state, name, V1, errors)
    subprocess.call([sys.executable, "experiment/assemble_draft.py", V1])
    write(OUT + "/stage1_done.md", "Stage 1 done. %s.md, 0 errors.\n" % V1)


def checklist_gaps(name, blocks):
    """one line per paragraph: NN-k | "a sentence copied from the draft" | ..."""
    path = os.path.join(CHECKS, name)
    lines = read(path).split("\n") if os.path.exists(path) else []
    gaps = []
    for i, para in enumerate([t for k, t in blocks if k in PROSE], 1):
        key = "%s-%d" % (name[:2], i)
        mine = [norm(ln) for ln in lines if re.match(r"^\W*%s\s*\|" % key, ln)]
        # from the first to the last quotation mark, so quotation marks inside the sentence are fine
        quotes = [m.group(1).strip(" .") for ln in mine for m in [re.search(r'\|\s*"(.+)"\s*\|', ln)] if m]
        if not any(len(q) >= min(15, len(norm(para)) - 2) and q in norm(para) for q in quotes):
            gaps.append("%s: 큰따옴표 안에 그 초안 문단의 문장이 있어야 한다. 그 문단은 \"%s\" 로 시작한다" % (key, norm(para)[:30]))
    return gaps


def stage2(state):
    if os.path.exists(OUT + "/stage2_done.md"):
        return
    for d in (V2, CHECKS):
        if not os.path.isdir(d):
            os.makedirs(d)
    for i, name in enumerate(SECTIONS):
        if name in state["reviewed"]:
            continue
        head = "단계 2 (다시 대조) %d/%d" % (i + 1, len(SECTIONS))
        path = os.path.join(V2, name)
        if not os.path.exists(path):
            shutil.copy(os.path.join(V1, name), path)
        draft = parse_blocks(read(path))
        if not os.path.exists(os.path.join(CHECKS, name)):
            mine = [t for k, t in draft if k in PROSE]
            want = [t for k, t in MODEL[name] if k in PROSE]
            lines = [head + ": 처음 보는 눈으로 %s 를 모범과 문단마다 견준다." % path, ""]
            for k, (w, h) in enumerate(zip(want, mine), 1):
                lines += ["[%s-%d] 모범: %s" % (name[:2], k, w), "[%s-%d] 초안: %s" % (name[:2], k, h), ""]
            lines += ["요점이 빠졌거나, 뜻·방향이 바뀌었거나, 모범에 없는 말이 있으면 %s 를 고쳐 쓴다." % path,
                      "그다음 write 도구로 %s/%s 를 쓴다. 문단마다 한 줄, 큰따옴표 안에는 (고친 뒤의) 초안 문장 하나를 글자 그대로:" % (CHECKS, name)]
            lines += ['%s-%d | "초안 문장" | 숫자 같음 | 방향 같음' % (name[:2], k) for k in range(1, len(mine) + 1)]
            ask(state, lines)
        errors = check(V2, name, waive=waived(state))
        if errors:
            refuse_section(state, name, V2, errors)
        gaps = checklist_gaps(name, draft)
        if gaps:
            key = name + " 점검표"
            if state["refused"].get(key, 0) < TRIES:
                state["refused"][key] = state["refused"].get(key, 0) + 1
                ask(state, [head + ": %s/%s 를 고쳐 쓴다." % (CHECKS, name)] + [" - " + g for g in gaps[:8]])
            state["unchecked"].append(name)
        state["reviewed"].append(name)
    errors = check(V2, waive=waived(state))
    if errors:
        name = errors[0]["where"][:5]
        refuse_section(state, name, V2, [e for e in errors if e["where"].startswith(name)])
    subprocess.call([sys.executable, "experiment/assemble_draft.py", V2])
    write(OUT + "/stage2_done.md", "Stage 2 done. %s.md, 0 errors.\n" % V2)


def stage3(state):
    script, docx, pdf = OUT + "/build_report.py", OUT + "/report.docx", OUT + "/report.pdf"
    usage = read(os.path.join(ROOT, "experiment", "docx_blocks.py")).split('"""')[1]
    if not os.path.exists(script):
        ask(state, ["단계 3 (배치): write 도구로 %s 를 쓴다. 입력은 %s.md, 출력은 %s." % (script, V2, docx),
                    "사용법:", usage])
    errors = check(V2, waive=waived(state))
    if errors:      # the sections were changed after stage 2 passed them
        name = errors[0]["where"][:5]
        refuse_section(state, name, V2, [e for e in errors if e["where"].startswith(name)])
    subprocess.call([sys.executable, "experiment/assemble_draft.py", V2])
    if os.path.exists(docx):
        os.remove(docx)
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, script], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=env)
    if r.returncode or not os.path.exists(docx):
        ask(state, ["%s 가 실패했다:" % script, r.stdout.decode("utf-8", "replace")[-1500:], "", "고쳐 쓴다. 사용법:", usage])
    out = subprocess.run([sys.executable, "experiment/check_docx.py", docx], stdout=subprocess.PIPE, env=env).stdout.decode("utf-8", "replace")
    fails = [ln for ln in out.splitlines() if ln.startswith("FAIL")]
    if fails or "layout:" not in out:
        ask(state, ["Word 파일 검사 실패. %s 를 고쳐 쓴다:" % script] + (fails or [out[-800:]]) + ["", "사용법:", usage])
    pages = "Microsoft Word 가 없어 report.pdf 를 만들지 못했고 쪽수를 재지 못했다."
    if os.name == "nt":
        r = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "experiment/export_pdf.ps1",
                            os.path.abspath(docx), os.path.abspath(pdf)], stdout=subprocess.PIPE)
        m = re.search(r"TOTAL=(\d+)\s+REFSTART=(\d+)", r.stdout.decode("utf-8", "replace"))
        if m:
            total, ref = int(m.group(1)), int(m.group(2))
            pages = "report.pdf 를 만들었다. 전체 %d쪽, 참고문헌은 %d쪽에서 시작한다." % (total, ref)
            if ref > TARGET_REF_PAGE:
                pages += " 목표(%d쪽 안)를 넘었다. 글은 고치지 않는다." % TARGET_REF_PAGE
    same = long_ = 0
    lacking = []
    for name, blocks in sorted(draft_sections(V2).items()):
        n = 0
        for (kind, w), (_, h) in zip(MODEL[name], blocks):
            if kind in PROSE:
                n += 1
                if word_problems(WORDS.get((name, n), []), w, h):
                    lacking.append("%s 문단 %d" % (name, n))
            if kind == "p":
                c, l = copied(w, h)
                same, long_ = same + len(c), long_ + len(l)
    easy = sorted(w for w in waived(state) if "문단" in w)
    facts = [pages, "30자 이상 문장 %d개 가운데 모범과 거의 같은 것: %d개." % (long_, same),
             "%d번 거절되어 베끼기·낱말 검사를 통과시킨 문단: %d개 %s" % (TRIES, len(easy), ", ".join(easy)),
             "낱말 검사를 끝내 못 맞춘 문단: %d개 %s" % (len(lacking), ", ".join(lacking)),
             "점검표를 끝내 맞추지 못한 절: %s" % (", ".join(state["unchecked"]) or "없음")]
    write(OUT + "/stage3_done.md", "Stage 3 done. %s, check_docx.py all PASS.\n" % docx)
    write(OUT + "/run_report.md", "# 실행 결과 (도구가 적음)\n\n" + "".join("- %s\n" % f for f in facts))
    print("\n".join(["ALL DONE. 만든 파일: " + docx] + facts))
    print("마지막 대답에는 위의 사실만 짧게 말한다.")


def main():
    console()
    os.chdir(ROOT)
    prepare_python()
    drift = check_lock()
    if drift:
        print("\n".join(["받은 파일이 바뀌었다. `git checkout -- <파일>` 로 되돌린 뒤 다시 실행한다:"] + drift[:10]))
        return
    for d in (OUT, V1):
        if not os.path.isdir(d):
            os.makedirs(d)
    state = load()
    stage1(state)
    stage2(state)
    write(STATE, json.dumps(state, ensure_ascii=False, indent=1))
    stage3(state)


if __name__ == "__main__":
    main()
