# -*- coding: utf-8 -*-
"""그림 2 (표적 선정 흐름과 연구 질문) — 논문 도식 형식. 모든 글자는 가운데 정렬.

내용의 출처: final/여성건강_4개암_질환타겟_선정조사_20261127.md (암별 표적, 14개)
             final/여성건강_주요타겟14개_동일기준_재비교_20261127.md (5개 보류 사유)
             final/여성건강_9개타겟_구조와비교물질_심층비교_20261128.md (9개 비교, PARP1 선택)
실행: python 그림02_표적선정흐름_논문형.py  → ../figures/그림02_표적선정흐름_논문형.png
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", 'figures', 'fig01.png')
FONT = "Malgun Gothic"
assert any(f.name == FONT for f in fm.fontManager.ttflist)
plt.rcParams["font.family"] = FONT

INK, GRAY, EDGE = "#1a1a1a", "#555555", "#4a4a4a"
BAND = "#eceff2"            # 제목 띠(옅은 회색)
HILITE, HILITE_BAND = "#e3eaf0", "#cbd8e3"   # 선택된 경로(그림 1의 강조색과 같은 계열)
NB = " "

W = 7.4
FS, FST, FSL, FSN = 9.8, 10.4, 10.0, 7.8      # 본문, 상자 제목, 단계 이름, 각주
fig = plt.figure(figsize=(W, 8.0), dpi=300)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(8.0, 0); ax.axis("off")
R = fig.canvas.get_renderer()

LX, CX, CW = 0.12, 1.34, 5.94
warn = []


def tw(txt, fs, bold=False):
    t = ax.text(0, 0, txt, fontsize=fs, fontweight="bold" if bold else "normal")
    w = t.get_window_extent(R).width / fig.dpi
    t.remove()
    return w


def ctext(x, y, txt, fs=FS, bold=False, color=INK, maxw=None):
    if maxw is not None and tw(txt, fs, bold) > maxw:
        warn.append((txt, round(tw(txt, fs, bold), 2), round(maxw, 2)))
    ax.text(x, y, txt, fontsize=fs, fontweight="bold" if bold else "normal", color=color, ha="center", va="center")


def box(x, y, w, h, title=None, lines=(), fill="white", band=BAND, dashed=False):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor=EDGE, lw=0.9,
                           linestyle=(0, (3, 2)) if dashed else "-"))
    top = 0.0
    if title:
        top = 0.34
        ax.add_patch(Rectangle((x, y), w, top, facecolor=band, edgecolor=EDGE, lw=0.9,
                               linestyle=(0, (3, 2)) if dashed else "-"))
        ctext(x + w / 2, y + top / 2, title, FST, True, maxw=w - 0.15)
    n = len(lines)
    lh = 0.205
    body_top = y + top
    cy = body_top + (h - top) / 2
    y0 = cy - (n - 1) * lh / 2
    for k, ln in enumerate(lines):
        ctext(x + w / 2, y0 + k * lh, ln, FS, False, maxw=w - 0.15)


def arrow(x, y0, y1):
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle="-|>", mutation_scale=9,
                                 color=INK, lw=1.0, shrinkA=0, shrinkB=0))


def step(y, h, num, name):
    ax.text(LX, y + h / 2, num, fontsize=FSL + 2, fontweight="bold", color=INK, ha="left", va="center")
    ax.text(LX + 0.24, y + h / 2, name, fontsize=FSL, color=INK, ha="left", va="center", linespacing=1.35)


mid = CX + CW / 2
GAP = 0.07

# 출발점
y = 0.15
box(CX, y, CW, 0.46, None, [], fill="white")
ctext(mid, y + 0.23, "여성 건강에 대한 관심", FST, True)
ax.text(LX, y + 0.23, "출발", fontsize=FSL, color=INK, ha="left", va="center")
arrow(mid, y + 0.46, y + 0.80)

# 1단계: 암별 표적 (안쪽 표)
y = 0.95
rows = [("유방암", "ESR1 · CYP19A1 · HER2 · CDK4 · CDK6 · PIK3CA · AKT1 · MTOR · PARP1"),
        ("난소암", "PARP1 · FAK · MEK1"),
        ("자궁내막암", "PGR · KDR"),
        ("자궁경부암", "TOP1")]
rh = 0.30
h1 = rh * len(rows)
c1 = 1.28
step(y, h1, "1", "암별 치료\n표적 조사")
ax.add_patch(Rectangle((CX, y), c1, h1, facecolor=BAND, edgecolor="none"))
ax.add_patch(Rectangle((CX, y), CW, h1, facecolor="none", edgecolor=EDGE, lw=0.9))
ax.plot([CX + c1, CX + c1], [y, y + h1], color=EDGE, lw=0.9)
for k, (c, t) in enumerate(rows):
    cy = y + k * rh + rh / 2
    if k:
        ax.plot([CX, CX + CW], [y + k * rh, y + k * rh], color="#b5b5b5", lw=0.6)
    ctext(CX + c1 / 2, cy, c, FS, True)
    ctext(CX + c1 + (CW - c1) / 2, cy, t, FS, False, maxw=CW - c1 - 0.12)
ctext(mid, y + h1 + 0.17,
      "NCI·FDA 자료에서 확인한 치료 표적 중 소분자 약이 작용하는 사람 단백질 14개 (PARP1 중복 제외)",
      8.6, False, GRAY, maxw=CW)
arrow(mid, y + h1 + 0.32, y + h1 + 0.64)

# 2단계: 구조 확인과 범위 축소
y = 2.86
h2 = 1.42
step(y, h2, "2", "구조 확인과\n범위 축소")
w9 = 2.96
box(CX, y, w9, h2, "상세 비교 9개", [
    "ESR1 · HER2 · CDK6 · PIK3CA",
    "AKT1 · PARP1 · KDR · FAK · PGR",
    "비교 항목",
    "결합 자리 상태 · 정할 사항 · 비교 물질"])
x5 = CX + w9 + GAP
box(x5, y, CW - w9 - GAP, h2, "이번 연구에서 쓰지 않은 5개", [
    "CDK4: 억제제가 붙은 구조 필요",
    "CYP19A1: 헴(철 포함 성분) 처리",
    "TOP1: DNA 동반 처리",
    "MEK1 · MTOR: 복합체 처리 설계"], dashed=True)
arrow(CX + w9 / 2, y + h2, y + h2 + 0.40)

# 3단계: 표적과 질환 선정
y = 4.74
h3 = 1.12
step(y, h3, "3", "표적·질환\n선정")
box(CX, y, CW, h3, f"표적 PARP1 (7KK4, B{NB}사슬) · 배경 질환 난소암", [
    "결합 자리 주변에 누락이 없고, 구조 속 올라파립이",
    "같은 실험의 기준 물질이다. 올라파립은 BRCA 변이가 있는",
    "난소암의 유지요법으로 승인되어 있다."], fill=HILITE, band=HILITE_BAND)
arrow(mid, y + h3, y + h3 + 0.40)

# 4단계: 연구 질문
y = 6.26
h4 = 0.92
step(y, h4, "4", "연구 질문")
box(CX, y, CW, h4, "승인 PARP 저해제의 약점은 혈액독성", [
    "빈혈 · 혈소판 감소 · 호중구 감소",
    "→ 혈액독성 예측을 선별 관문으로 먼저 적용하고, 통과한 분자만 도킹한다"])

# 각주
y = 7.38
for k, ln in enumerate([
        "자료: 암별 표적은 NCI·FDA 자료, 구조는 PDB 원본과 wwPDB 검증 보고서, 비교 물질은 ChEMBL 동일 실험 기록 (2026-11-27~28 점검).",
        "선택 기준은 암의 중요도가 아니라 이번 과제를 수행할 조건(구조·비교 물질)이다. 9개 비교는 대표 구조 한 개씩의 비교이며,",
        "모든 PDB 구조의 전수 비교가 아니다. 쓰지 않은 5개는 영구 탈락이 아니다."]):
    ax.text(LX + 0.02, y + k * 0.15, ln, fontsize=FSN, color=GRAY, ha="left", va="center")
total = y + 3 * 0.15 + 0.10
fig.set_size_inches(W, total)
ax.set_ylim(total, 0)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
fig.savefig(OUT, dpi=300, facecolor="white")
print("saved", os.path.abspath(OUT), "height_in", round(total, 2))
for w_ in warn:
    print("WIDTH WARN", w_)
