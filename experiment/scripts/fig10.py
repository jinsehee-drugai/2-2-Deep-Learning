# -*- coding: utf-8 -*-
# 그림 17 (본 흐름 30개와 생성물 30개의 사후 점검 비교).
# 입력: data/기존30_사후ADMET_판정.csv, data/상위30_사후ADMET_판정.csv
# 출력: ../figures/그림17_사후점검_두목록비교.png
import sys, os, io, csv, statistics as S
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
for c in ('Malgun Gothic', 'NanumGothic', 'Gulim'):
    if any(c == f.name for f in font_manager.fontManager.ttflist):
        matplotlib.rcParams['font.family'] = c; break
matplotlib.rcParams['axes.unicode_minus'] = False
INK = '#191919'; INK2 = '#5f5f5f'; BLUE = '#1757ac'; ORG = '#e08214'
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
A = list(csv.DictReader(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '기존30_사후ADMET_판정.csv'), encoding='utf-8-sig')))
G = list(csv.DictReader(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '상위30_사후ADMET_판정.csv'), encoding='utf-8-sig')))
f = lambda R, k: [float(r[k]) for r in R]
CRIT = [('hERG ≥ 0.90', lambda R: sum(x >= 0.9 for x in f(R, 'hERG'))),
        ('Ames ≥ 0.80', lambda R: sum(r['AMES통과'] == '0' for r in R)),
        ('CYP1A2 ≥ 0.5', lambda R: sum(x >= .5 for x in f(R, 'CYP1A2_Veith'))),
        ('CYP2C19 ≥ 0.5', lambda R: sum(x >= .5 for x in f(R, 'CYP2C19_Veith'))),
        ('CYP2C9 ≥ 0.5', lambda R: sum(x >= .5 for x in f(R, 'CYP2C9_Veith'))),
        ('CYP2D6 ≥ 0.5', lambda R: sum(x >= .5 for x in f(R, 'CYP2D6_Veith'))),
        ('CYP3A4 ≥ 0.5', lambda R: sum(x >= .5 for x in f(R, 'CYP3A4_Veith'))),
        ('logS < -5.0', lambda R: sum(x < -5.0 for x in f(R, 'logS'))),
        ('PAINS 해당', lambda R: sum(r['PAINS'] == '1' for r in R)),
        ('Brenk 해당', lambda R: sum(r['Brenk'] == '1' for r in R))]
va = [fn(A) for _, fn in CRIT]; vg = [fn(G) for _, fn in CRIT]
fig = plt.figure(figsize=(11.0, 6.6))
ax = fig.add_axes([0.13, 0.17, 0.38, 0.66])
y = np.arange(len(CRIT))[::-1]
ax.barh(y + 0.19, va, 0.36, color=BLUE, label='본 흐름 30개 (3.3절)')
ax.barh(y - 0.19, vg, 0.36, color=ORG, label='생성물 30개 (4.2절)')
for yy, a, g in zip(y, va, vg):
    ax.text(a + 0.4, yy + 0.19, str(a), va='center', fontsize=10, color=BLUE)
    ax.text(g + 0.4, yy - 0.19, str(g), va='center', fontsize=10, color=ORG, weight='bold')
ax.set_yticks(y); ax.set_yticklabels([c for c, _ in CRIT], fontsize=10.5)
ax.set_xlim(0, 30); ax.set_xlabel('기준에 미달한 분자 수 (30개 중)', fontsize=10.5, color=INK2)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(loc='lower right', bbox_to_anchor=(1.0, 0.0), fontsize=10, frameon=False)
fig.text(0.02, 0.95, '사후 점검 — 같은 기준을 두 목록에 같은 도구로 적용했다', fontsize=14.5, weight='bold', color=INK, va='top')
fig.text(0.02, 0.89, 'A. 기준별 미달 분자 수', fontsize=11.5, weight='bold', color=INK, va='top')
fig.text(0.58, 0.89, 'B. 예측값의 분포 (점 하나가 분자 하나)', fontsize=11.5, weight='bold', color=INK, va='top')
rng = np.random.default_rng(20261216)
for j, (key, name, thr) in enumerate([('hERG', 'hERG 예측값', 0.90), ('CYP3A4_Veith', 'CYP3A4 예측값', 0.5)]):
    bx = fig.add_axes([0.58 + j * 0.205, 0.17, 0.17, 0.66])
    for xi, (R, col) in enumerate(((A, BLUE), (G, ORG))):
        v = np.array(f(R, key)); bx.scatter(xi + rng.uniform(-0.17, 0.17, len(v)), v, s=26, color=col, alpha=0.85, edgecolor='white', linewidth=0.4, zorder=3)
        bx.hlines(S.median(v), xi - 0.30, xi + 0.30, color=INK, linewidth=2, zorder=4)
        bx.text(xi + 0.33, S.median(v), '%.2f' % S.median(v), ha='left', va='center', fontsize=9.5, color=INK, weight='bold', zorder=5)
    bx.axhline(thr, color='#c0392b', linestyle='--', linewidth=1.2, zorder=2); bx.text(-0.55, thr + 0.012, '문턱 %.2f' % thr, ha='left', va='bottom', fontsize=9.5, color='#c0392b')
    bx.set_ylim(0, 1.0); bx.set_xlim(-0.6, 1.9); bx.set_xticks([0, 1]); bx.set_xticklabels(['본 흐름', '생성물'], fontsize=10.5)
    bx.set_title(name, fontsize=10.5, color=INK, pad=6)
    for s in ('top', 'right'): bx.spines[s].set_visible(False)
    if j: bx.set_yticklabels([])
out = os.path.join(HERE, '..', 'figures', 'fig10.png')
fig.savefig(out, dpi=170, facecolor='white')
print('저장', os.path.normpath(out), os.path.getsize(out), va, vg)
