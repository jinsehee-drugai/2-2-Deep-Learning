# -*- coding: utf-8 -*-
# 그림 10: 용해도 통과 기준 logS ≥ -5.0을 어디에 그었는지.
# 입력: data/최종후보_424개_용해도포함_20261213.csv  (후보 424개의 logS_AqSolDB, AqSolDB 학습 모델의 예측)
#       final\PARP1_ADMET_실제선별_20261203\drug24_comparison.csv      (같은 모델로 예측한 PARP 약의 logS)
# 출력: ../figures/그림10_용해도_통과기준.png
import os, io, csv
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
matplotlib.rcParams['font.family'] = 'Malgun Gothic'; matplotlib.rcParams['axes.unicode_minus'] = False
HERE = os.path.dirname(os.path.abspath(__file__))
CAND = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '최종후보_424개_용해도포함_20261213.csv')
DRUG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'drug24_comparison.csv')
INK = '#191919'; INK2 = '#6b6b6b'; BLUE = '#2379dd'; RED = '#e8474c'; GRAY = '#c8ccd2'
rd = lambda p: list(csv.DictReader(io.open(p, encoding='utf-8-sig')))
v = np.array([float(r['logS_AqSolDB']) for r in rd(CAND)]); assert len(v) == 424
names = {'olaparib': '올라파립', 'niraparib': '니라파립', 'rucaparib': '루카파립', 'fuzuloparib': '플루조파립', 'pamiparib': '파미파립', 'senaparib': '세나파립'}
dr = rd(DRUG); cols = list(dr[0].keys())
nc = [c for c in cols if c.lower() in ('name', 'drug', 'drug_name')][0]
sc = [c for c in cols if 'solub' in c.lower() or 'logs' in c.lower()][0]
pts = sorted([(float(r[sc]), names[r[nc].strip().lower()]) for r in dr if r[nc].strip().lower() in names])
assert len(pts) == 6, pts
fig, ax = plt.subplots(figsize=(9.6, 5.0))
fig.subplots_adjust(left=0.07, right=0.975, top=0.80, bottom=0.15)
bins = np.arange(-7.0, -0.99, 0.25)
n, _, patches = ax.hist(v, bins=bins, color=GRAY, edgecolor='white', linewidth=0.8, zorder=2)
for p, left in zip(patches, bins[:-1]):
    if left >= -5.0: p.set_facecolor('#aec9ec')
ymax = n.max(); ax.set_ylim(-0.42 * ymax, ymax * 1.18)
ax.axvline(-5.0, color=RED, lw=2.0, zorder=4); ax.axvline(-4.0, ymin=0.2625, color='#888', lw=1.2, ls=(0, (4, 3)), zorder=3)
ax.text(-5.04, ymax * 1.10, '통과 기준 -5.0', ha='right', va='center', fontsize=11.5, weight='bold', color=RED)
ax.text(-3.96, ymax * 1.10, '-4.0으로 올리면', ha='left', va='center', fontsize=10.5, color='#555')
ax.text(-6.95, ymax * 0.93, '통과 못 함 %d개' % (v < -5.0).sum(), ha='left', fontsize=11, color=INK2)
ax.text(-2.9, ymax * 0.80, '통과 %d개' % (v >= -5.0).sum(), ha='left', fontsize=11.5, color='#3b6aa6', weight='bold')
for i, (x, nm) in enumerate(pts):
    ax.plot([x], [-0.08 * ymax], 'o', color=BLUE, markersize=8, markeredgecolor='white', markeredgewidth=0.8, zorder=5)
    dy = (-0.17, -0.26, -0.35)[i % 3]
    ax.text(x + (0.05 if nm == '세나파립' else 0), dy * ymax, '%s %.2f' % (nm, x), ha='left' if nm == '세나파립' else 'center', va='center', fontsize=8.8, color=INK)
ax.set_yticks([]); ax.set_xlim(-7.0, -1.0)
for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
ax.set_xlabel('예측 용해도 logS (오른쪽일수록 물에 잘 녹는다)', fontsize=10.5, color=INK2)
ax.tick_params(length=0, colors=INK2)
fig.text(0.012, 0.935, '용해도 통과 기준 logS ≥ -5.0을 그은 자리', fontsize=16.5, weight='bold', color=INK)
fig.text(0.012, 0.875, '막대는 후보 424개의 logS 분포, 파란 점은 같은 모델로 예측한 PARP 저해제 6종이다. 세나파립(-4.98)이 기준 바로 안쪽에 있다.', fontsize=10.2, color=INK2)
fig.text(0.012, 0.025, 'AqSolDB로 학습한 예측값이며 실측 용해도가 아니다. 그림에는 같은 모델의 예측값을 찾은 PARP 약 6종만 그렸다.', fontsize=9.0, color=INK2)
out = os.path.join(HERE, '..', 'figures', 'fig08.png')
fig.savefig(out, dpi=170, facecolor='white'); print('저장', os.path.abspath(out))
