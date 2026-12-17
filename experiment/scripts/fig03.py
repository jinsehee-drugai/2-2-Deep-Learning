# -*- coding: utf-8 -*-
# 그림 3 (모델 6종의 역할과 처리 규모) 정리판: '모델 종류' 패널을 빼고 두 패널을 위아래로 크게 배치, 색 범례 추가.
# 처리 수는 용어통일\fig03.py 와 같은 값이다. 출력: ../figures/그림03_모델6종_역할과규모_정리.png
import sys, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib import font_manager
from matplotlib.patches import Rectangle, Patch
for c in ('Malgun Gothic', 'NanumGothic', 'Gulim'):
    if any(c == f.name for f in font_manager.fontManager.ttflist):
        matplotlib.rcParams['font.family'] = c; break
matplotlib.rcParams['axes.unicode_minus'] = False
INK = '#191919'; INK2 = '#555555'; BLUE = '#1757ac'; ORG = '#e08214'; GREY = '#bdbdbd'; GRN = '#2b7a4b'; PUR = '#7a5ea8'; TEAL = '#12808a'

fig = plt.figure(figsize=(9.6, 10.6))
M = [('ADMET-AI 2.0.1', 'ADMET 18항목', 2400868, 0, BLUE),
     ('ADMETlab 3.0', '혈액독성', 577991, 29217, BLUE),
     ('GNINA 1.3.3', 'PARP1 결합', 198217, 12972, ORG),
     ('REINVENT 4.8.24', '유사 구조 생성', 0, 57250, GRN),
     ('ADMET-AI', '용해도(logS)', 424, 0, BLUE),
     ('PARPi-Predict', 'PARP1 활성', 654, 0, GREY),
     ('ProTox 3.0', '독성 교차 확인', 99, 0, TEAL)]

# ── A. 무엇을 얼마나 처리했나
fig.text(0.03, 0.972, 'A. 무엇을 얼마나 처리했나', fontsize=14, weight='bold', color=INK)
ax = fig.add_axes([0.235, 0.668, 0.735, 0.285])
ypos = np.arange(len(M))[::-1]
for y, (nm, role, a, b, c) in zip(ypos, M):
    if a: ax.barh(y, a, height=.56, color=c, zorder=3)
    if b: ax.barh(y, b, left=a if a else 0, height=.56, color=c, alpha=.42, zorder=3)
    tot = a + b
    lab = '{:,}'.format(tot) + ('  (기존 {:,} + 생성물 {:,})'.format(a, b) if a and b else '')
    if nm == 'ProTox 3.0': lab = '99  (입력 100개 중 결과를 받은 수)'
    ax.text(tot * 1.13, y, lab, va='center', fontsize=10.6, weight='bold', color=INK2 if c == GREY else c)
ax.set_yticks(ypos); ax.set_yticklabels(['%s\n%s' % (m[0], m[1]) for m in M], fontsize=10.6, linespacing=1.45)
ax.set_xscale('log'); ax.set_xlim(30, 6.0e7)
ax.set_xticks([1e2, 1e3, 1e4, 1e5, 1e6]); ax.set_xticklabels(['100', '1천', '1만', '10만', '100만'], fontsize=10)
ax.set_xlabel('처리한 분자 수 (로그 축)', fontsize=10.6, color=INK2)
ax.tick_params(length=0); ax.grid(axis='x', color='#eeeeee', lw=.8, zorder=0); ax.set_axisbelow(True)
for sp in ('top', 'right', 'left'): ax.spines[sp].set_visible(False)
ax.spines['bottom'].set_color('#cccccc')
handles = [Patch(color=BLUE, label='성질·독성 예측(ADMET)'), Patch(color=ORG, label='도킹(결합 예측)'),
           Patch(color=GRN, label='분자 생성'), Patch(color=GREY, label='평가만 하고 채택하지 않음'),
           Patch(color=TEAL, label='교차 확인만(선별에 쓰지 않음)'),
           Patch(facecolor='#9a9a9a', label='진한 색: 원본 선별'), Patch(facecolor='#9a9a9a', alpha=.42, label='연한 색: 생성물 재평가')]
leg = ax.legend(handles=handles, loc='lower right', bbox_to_anchor=(1.0, 0.0), fontsize=9.6, frameon=False,
                ncol=1, handlelength=1.1, handleheight=0.9, labelspacing=0.55, borderaxespad=0.2)
for t in leg.get_texts(): t.set_color(INK2)


# ── B. 파이프라인의 어디에 붙는가 (본 흐름 한 줄 + 추가 점수 항목 한 줄)
fig.text(0.03, 0.590, 'B. 파이프라인의 어디에 붙는가', fontsize=14, weight='bold', color=INK)
ax2 = fig.add_axes([0.03, 0.115, 0.94, 0.455])
W, H = 0.86, 0.95
Y1, Y2 = 3.0, 0.0          # 위 줄(본 흐름), 아래 줄(추가 점수 항목)의 아래 변
def box(x, y, txt, kind):
    fc, ec = {'main': ('#eef3f9', '#c9d3de'), 'gen': ('#e9f2ec', '#bcd3c4'), 'fin': ('#dbe7f5', '#7fa3cf'), 'genfin': ('#d5e9dc', '#7fb28f')}[kind]
    ax2.add_patch(Rectangle((x - W / 2, y), W, H, facecolor=fc, edgecolor=ec, lw=.9))
    ax2.text(x, y + H / 2, txt, ha='center', va='center', fontsize=10, linespacing=1.5, color=INK, weight='bold' if kind in ('fin', 'genfin') else 'normal')
def arrow(x0, x1, y):
    ax2.annotate('', xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle='->', color='#999', lw=1.3))
ROW1 = ['ChEMBL 37\n290만', '물성·ADMET\n57.8만', '혈액독성\n19.8만', '도킹\n12.5만', '후보\n424', '상위 30\n기존 후보']
for i, t in enumerate(ROW1):
    box(i, Y1, t, 'fin' if i == 5 else 'main')
    if i < len(ROW1) - 1: arrow(i + W / 2 + 0.01, i + 1 - W / 2 - 0.01, Y1 + H / 2)
ROW2 = ['출발 구조\n230', '생성\n5.7만', '도킹 성공\n1.1만', '상위 30\n생성물']
X2 = [4, 5, 6, 7]
for x, t in zip(X2, ROW2):
    box(x, Y2, t, 'genfin' if x == 7 else 'gen')
    if x < 7: arrow(x + W / 2 + 0.01, x + 1 - W / 2 - 0.01, Y2 + H / 2)
# 후보 424 → 출발 구조 230
ax2.plot([4, 4], [Y1, Y2 + H + 0.35], color='#999', lw=1.3)
ax2.annotate('', xy=(4, Y2 + H + 0.02), xytext=(4, Y2 + H + 0.35), arrowprops=dict(arrowstyle='->', color='#999', lw=1.3))
ax2.text(4.1, (Y1 + Y2 + H) / 2 - 0.05, '424개 중 230개', fontsize=9.4, color=INK2, va='center')
# 모델 표시: 위 줄은 위쪽 줄기, 아래 줄은 아래쪽 줄기
UP = [('ADMET-AI', 1.0, 4.75, BLUE), ('ADMETlab 3.0', 2.0, 5.55, BLUE), ('GNINA', 3.0, 4.75, ORG), ('ADMET-AI\n용해도', 4.0, 5.55, BLUE), ('ProTox 3.0\n교차 확인', 5.0, 4.75, TEAL)]
for nm, xx, yy, c in UP:
    two = '\n' in nm
    ax2.plot([xx, xx], [Y1 + H + 0.03, yy - (0.5 if two else 0.2)], color=c, lw=1.4, zorder=3)
    ax2.plot([xx], [Y1 + H + 0.03], marker='o', color=c, ms=4.6, zorder=4)
    ax2.text(xx, yy - (0.45 if two else 0.15), nm, ha='center', va='bottom', fontsize=10.2, weight='bold', color=c, linespacing=1.4)
DN = [('REINVENT', 5.0, -0.95, GRN), ('ADMETlab 3.0 · GNINA\n다시 한 번', 6.0, -2.15, PUR)]
for nm, xx, yy, c in DN:
    two = '\n' in nm
    ax2.plot([xx, xx], [Y2 - 0.03, yy + (0.55 if two else 0.28)], color=c, lw=1.4, zorder=3)
    ax2.plot([xx], [Y2 - 0.03], marker='o', color=c, ms=4.6, zorder=4)
    ax2.text(xx, yy + (0.5 if two else 0.22), nm, ha='center', va='top', fontsize=10.2, weight='bold', color=c, linespacing=1.4)
ax2.text(-0.45, 2.05, '위 줄: 본 흐름(3장)\n기존 후보 424개에서 상위 30개를 뽑는다', fontsize=10, color=BLUE, va='center', linespacing=1.5)
ax2.text(-0.45, 0.45, '아래 줄: 추가 점수 항목(별도 장)\n후보 중 230개를 출발 구조로 분자를 생성하고,\n같은 관문에 다시 걸어 상위 30개를 뽑는다', fontsize=10, color=GRN, va='center', linespacing=1.5)
ax2.set_xlim(-0.55, 7.65); ax2.set_ylim(-3.0, 6.2); ax2.axis('off')

# ── 주석
notes = ['ADMETlab 3.0과 GNINA는 생성물에도 한 번 더 썼다. 같은 설정, 같은 가중치다.',
         '처리한 수는 각 모델이 실제로 예측을 돌린 분자 수이며, 단계별로 남은 분자 수(그림 5)와 다르다.',
         'ADMET-AI와 ADMETlab은 서로 다른 기관의 별개 모델이다. 혈액독성은 ADMET-AI에 없는 항목이라 ADMETlab 3.0을 따로 썼다.',
         'PARPi-Predict는 평가만 하고 채택하지 않았다(그림 17).',
         'ProTox 3.0은 선별에 쓰지 않고, 최종 후보 30개 등 99개를 웹에서 하나씩 돌려 ADMET-AI 경고와 견주었다(3.6절).']
for k, t in enumerate(notes):
    fig.text(0.03, 0.085 - 0.026 * k, t, fontsize=9.4, color=INK2)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures', 'fig03.png')
os.makedirs(os.path.dirname(out), exist_ok=True)
fig.savefig(out, dpi=200, facecolor='white', bbox_inches='tight')
print('저장', os.path.normpath(out), os.path.getsize(out), 'B')
