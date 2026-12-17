# -*- coding: utf-8 -*-
"""그림 1 (표적 9개 비교) — 논문 표 형식(three-line table)으로 다시 그린다.

수치와 문구의 출처: final/여성건강_9개타겟_구조와비교물질_심층비교_20261128.md
  - 해상도·리간드 RSCC: 같은 문서 3절의 사슬별 표 (대표 PDB 구조 1개 기준)
  - 확인 사항: 같은 문서 3절 '확인된 상태'·'필요한 준비'
실행: python 그림01_표적9개비교_논문형.py  → ../figures/그림01_표적9개비교_논문형.png
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", 'figures', 'fig02.png')

FONT = "Malgun Gothic"
assert any(f.name == FONT for f in fm.fontManager.ttflist), "맑은 고딕이 필요하다"
plt.rcParams["font.family"] = FONT
plt.rcParams["axes.unicode_minus"] = False

INK = "#1a1a1a"
GRAY = "#555555"
RULE = "#1a1a1a"
HAIR = "#c9c9c9"
HILITE = "#e3eaf0"   # PARP1 행 강조(회색에 가까운 옅은 하늘색)

# (타겟, PDB(사슬), 해상도 Å, 리간드 RSCC, 확인할 사항, 판단)
ROWS = [
    ("PARP1", "7KK4 (B)", "1.96", "0.949",
     "약이 붙는 자리 주변에 빠진 부분이 없고, 구조 속 올라파립이 같은 실험의 기준 물질이기도 하다. 올라파립을 떼어 내고 두 사슬 중 B를 쓰면 된다", "따로 정할 것이\n없음", 1),
    ("ESR1", "3ERT (A)", "1.90", "—",
     "자리에서 조금 떨어진 곳의 일부 원자가 빠져 있고, 아미노산 하나는 위치가 두 가지로 기록돼 있다. 붙는 것과 억제하는 것을 구분해야 한다", "정할 사항이\n있음", 2),
    ("HER2", "3PP0 (A)", "2.25", "0.961",
     "연구용으로 바꾼 아미노산 3개가 있어, 실제 단백질에 어디까지 적용되는지 설명해야 한다", "정할 사항이\n있음", 2),
    ("AKT1", "4GV1 (A)", "1.49", "0.969",
     "인산기가 붙은 아미노산 1개와 원래 서열과 다른 2곳이 있어, 이 상태를 유지할 방법을 정해야 한다", "정할 사항이\n있음", 2),
    ("FAK", "6YOJ (A)", "1.36", "0.985",
     "자리에서 약 6 Å 떨어진 곳에 빠진 구간이 있고, 주변 아미노산 3개는 위치가 두 가지로 기록돼 있다", "정할 사항이\n있음", 2),
    ("PGR", "1SQN (A/B)", "1.45", "0.961 / 0.946",
     "사슬마다 빠진 부분과 구조 경고가 다르다. 붙는 것과 호르몬처럼 작용하는 것을 구분해야 한다", "정할 사항이\n있음", 2),
    ("CDK6", "5L2I (A)", "2.75", "0.884",
     "빠진 구간이 4곳이다. 짝 단백질(cyclin) 없이 찍은 구조여서, 짝과 함께 한 실험 결과와 차이가 있을 수 있다", "구조 보완이\n필요함", 3),
    ("PIK3CA", "4JPS (A)", "2.20", "0.963",
     "빠진 구간이 자리 가까이 있고 함께 찍힌 다른 단백질(p85)을 처리해야 한다. 환자에게 흔한 변이는 다른 구조가 필요하다", "구조 보완이\n필요함", 3),
    ("KDR", "3WZD (A)", "1.57", "0.967",
     "자리 바로 옆에 빠진 구간과 일부 원자가 빠진 아미노산이 있고, 시료 처리에 쓴 첨가물이 붙어 있다", "구조 보완이\n필요함", 3),
]
HEAD = ["타겟", "대표 구조\n(PDB, 사슬)", "해상도\n(Å)", "리간드\nRSCC", "준비 시 확인할 사항", "판단"]
NOTE = ("판단: 도킹에 쓰려면 구조 파일을 손봐야 하며, 빠진 부분·변이·함께 찍힌 단백질을 어떻게 다룰지 정할 사항이 얼마나 있는가로 "
        "세 단계로 나눴다. 해상도와 RSCC(리간드 모델과 실험 전자밀도의 일치도, 1에 가까울수록 일치)는 대표 구조 한 개의 값이며 "
        "단계를 정하는 데 쓰지 않았다. PARP1이 모든 항목에서 가장 낫다는 뜻은 아니며, 대체 구조를 찾으면 판단이 달라질 수 있다. "
        "ESR1 원본 검증 자료에는 RSCC가 없다.\n"
        "자료: 각 PDB 원본 좌표와 wwPDB 검증 보고서, ChEMBL 동일 실험 기록 (2026-11-28 점검).")

W, H = 7.4, 5.2                       # inch
fig = plt.figure(figsize=(W, H), dpi=300)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")
renderer = fig.canvas.get_renderer()

# 열 위치(왼쪽 x, 너비) — inch
X0, X1 = 0.12, W - 0.12
cols = [("l", 0.12, 0.70), ("l", 0.86, 0.98), ("c", 1.84, 0.58), ("c", 2.42, 0.84), ("l", 3.34, 2.86), ("c", 6.20, 1.08)]
CPAD = 0.06
FS, FSH, FSN = 8.2, 8.4, 6.9


def wrap(text, width_in, fs, bold=False):
    """공백 기준(없으면 글자 기준)으로 width_in 안에 들어가게 줄바꿈."""
    out, cur = [], ""
    for ch in text:
        trial = cur + ch
        t = ax.text(0, 0, trial, fontsize=fs, fontweight="bold" if bold else "normal")
        w = t.get_window_extent(renderer).width / fig.dpi
        t.remove()
        if w > width_in and cur:
            # 가능하면 마지막 공백에서 끊는다
            k = cur.rfind(" ")
            if k > 0 and (len(cur) - k) < 14:
                out.append(cur[:k]); cur = cur[k + 1:] + ch
            else:
                out.append(cur); cur = ch
        else:
            cur = trial
    if cur:
        out.append(cur)
    return out


LH = 0.148                              # 줄 간격(inch)
y = 0.16
# 위 굵은 선
ax.plot([X0, X1], [y, y], color=RULE, lw=1.4, solid_capstyle="butt")
y += 0.04
hh = 0.36
for (al, x, w), htxt in zip(cols, HEAD):
    tx = x + CPAD if al == "l" else x + w / 2
    ax.text(tx, y + hh / 2, htxt, fontsize=FSH, fontweight="bold", color=INK,
            ha="left" if al == "l" else "center", va="center", linespacing=1.15)
y += hh + 0.03
ax.plot([X0, X1], [y, y], color=RULE, lw=0.8, solid_capstyle="butt")

for i, (tg, pdb, res, rscc, note, verdict, tier) in enumerate(ROWS):
    lines = wrap(note, cols[4][2] - 2 * CPAD, FS)
    nl = max(len(lines), 1)
    rh = nl * LH + 0.14
    hl = (i == 0)
    if hl:
        ax.add_patch(plt.Rectangle((X0, y), X1 - X0, rh, facecolor=HILITE, edgecolor="none", zorder=0))
    cy = y + rh / 2
    bold = hl
    ax.text(cols[0][1] + CPAD, cy, tg, fontsize=FS, fontweight="bold", color=INK, ha="left", va="center")
    ax.text(cols[1][1] + CPAD, cy, pdb, fontsize=FS, color=INK, ha="left", va="center")
    ax.text(cols[2][1] + cols[2][2] / 2, cy, res, fontsize=FS, color=INK, ha="center", va="center")
    ax.text(cols[3][1] + cols[3][2] / 2, cy, rscc, fontsize=FS, color=INK, ha="center", va="center")
    ty = cy - (nl - 1) * LH / 2
    for k, ln in enumerate(lines):
        ax.text(cols[4][1] + CPAD, ty + k * LH, ln, fontsize=FS, color=INK, ha="left", va="center")
    ax.text(cols[5][1] + cols[5][2] / 2, cy, verdict, fontsize=FS, fontweight="bold" if bold else "normal",
            color=INK, ha="center", va="center", linespacing=1.25)
    y += rh
    last = (i == len(ROWS) - 1)
    if not last:
        nxt = ROWS[i + 1][6]
        if nxt != tier:      # 단계가 바뀌는 곳은 조금 진한 선
            ax.plot([X0, X1], [y, y], color="#8a8a8a", lw=0.8, solid_capstyle="butt")
        else:
            ax.plot([X0, X1], [y, y], color=HAIR, lw=0.5, solid_capstyle="butt")

# 아래 굵은 선
ax.plot([X0, X1], [y, y], color=RULE, lw=1.4, solid_capstyle="butt")
y += 0.10
for para in NOTE.split("\n"):
    for ln in wrap(para, X1 - X0 - 0.04, FSN):
        ax.text(X0 + 0.02, y + 0.06, ln, fontsize=FSN, color=GRAY, ha="left", va="center")
        y += 0.118
    y += 0.02
y += 0.06
fig.set_size_inches(W, y)
ax.set_ylim(y, 0)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
fig.savefig(OUT, dpi=300, facecolor="white")
print("saved", os.path.abspath(OUT), "size_in", (W, round(y, 2)))
