# -*- coding: utf-8 -*-
# 그림 4 (혈액독성 통과 기준 0.7과 0.3 — 도킹할 분자 수와 어림한 도킹 시간 비교).
# 이전 그림 4(용어통일\fig04.py)의 가운데 패널만 남기고 용어를 "통과 기준"으로 바꿨다. 데이터 파일은 읽지 않는다.
# 수치의 출처(보고서 2.3절): 0.7 미만 통과 498,797개, 0.3 미만 통과 198,217개, 그 차이 300,580개,
#   계획 단계에서 GPU 한 장으로 어림한 도킹 시간 19.6일과 7.8일(그림 7의 실측으로 다시 환산해도 비율 약 2.5배는 같다).
# 출력: ../figures/그림04_통과기준_손익.png
import os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
matplotlib.rcParams['font.family'] = 'Malgun Gothic'
matplotlib.rcParams['axes.unicode_minus'] = False
INK = '#191919'; INK2 = '#6b6b6b'; BLUE = '#1757ac'; ORG = '#e08214'; RED = '#b2182b'

fig = plt.figure(figsize=(7.4, 5.0))
ax = fig.add_axes([0.16, 0.27, 0.78, 0.55])
x = [0, 1]; cand = [498797, 198217]; days = [19.6, 7.8]
bars = ax.bar(x, cand, width=0.52, color=['#e8a76a', BLUE], zorder=3)
for bb, n, d in zip(bars, cand, days):
    ax.text(bb.get_x() + bb.get_width() / 2, n + 16000, '{:,}'.format(n), ha='center', fontsize=12.5, weight='bold', color=INK)
    ax.text(bb.get_x() + bb.get_width() / 2, n * 0.46, '도킹\n약 %.1f일' % d, ha='center', va='center',
            fontsize=12.5, weight='bold', color='white', linespacing=1.5)
ax.annotate('', xy=(0.74, 215000), xytext=(0.26, 480000), arrowprops=dict(arrowstyle='->', color=RED, lw=2.0))
ax.text(0.80, 405000, '-300,580', fontsize=12.5, color=RED, weight='bold', ha='center')
ax.set_xticks(x)
ax.set_xticklabels(['0.7 미만 통과\n(원래 설계)', '0.3 미만 통과\n(실제 사용)'], fontsize=11, linespacing=1.5)
ax.set_ylabel('도킹 대상 수', fontsize=10.5, color=INK2)
ax.set_ylim(0, 585000); ax.set_yticks([0, 200000, 400000]); ax.set_yticklabels(['0', '20만', '40만'], fontsize=10)
ax.tick_params(length=0); ax.grid(axis='y', color='#f3f3f3', lw=.8, zorder=0); ax.set_axisbelow(True)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
for s in ('bottom', 'left'): ax.spines[s].set_color('#ddd')
fig.text(0.16, 0.925, '혈액독성 통과 기준 0.7과 0.3 — 도킹할 분자 수와 시간 비교', fontsize=14, weight='bold', color=INK)
fig.text(0.16, 0.875, '0.3과 0.7은 ADMETlab 3.0이 제시한 해석 구간의 경계다.', fontsize=9.6, color=INK2)
fig.text(0.16, 0.085, '도킹 계획 시간이 19.6일에서 7.8일로 줄었다(GPU 한 장 어림값).', fontsize=10.5, color=INK, weight='bold')
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures', 'fig05.png')
fig.savefig(out, dpi=200, facecolor='white')
print('저장', os.path.abspath(out))
