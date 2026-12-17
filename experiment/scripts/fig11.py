# -*- coding: utf-8 -*-
# 그림 19 (결합 효율과 분자 크기). 입력: data/merged.json(생성물 11,426개), 세 목록 CSV
# 출력: ../figures/그림19_결합효율과분자크기.png
import sys, os, io, csv, json, statistics as S
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
for c in ('Malgun Gothic', 'NanumGothic', 'Gulim'):
    if any(c == f.name for f in font_manager.fontManager.ttflist):
        matplotlib.rcParams['font.family'] = c; break
matplotlib.rcParams['axes.unicode_minus'] = False
INK = '#191919'; INK2 = '#5f5f5f'; BLUE = '#1757ac'; ORG = '#e08214'; TEAL = '#2a9d8f'
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
R = json.load(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'merged.json'), encoding='utf-8'))['rows']
ha = np.array([r['HA'] for r in R]); le = np.array([-r['aff'] / r['HA'] for r in R])
L1 = list(csv.DictReader(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '1_기존292_상위30.csv'), encoding='utf-8-sig')))
L2 = list(csv.DictReader(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '2_생성물11426_상위30.csv'), encoding='utf-8-sig')))
top = np.argsort(-le)[:30]
med = float(np.median(le))
fig, ax = plt.subplots(figsize=(10.0, 4.9))
rng = np.random.default_rng(1)
ax.scatter(ha + rng.uniform(-0.25, 0.25, len(ha)), le, s=5, color='#b9b9b9', alpha=0.45, linewidth=0, label='생성물 도킹 성공 11,426개', rasterized=True)
ax.scatter(ha[top] + rng.uniform(-0.2, 0.2, 30), le[top], s=26, color=TEAL, edgecolor='white', linewidth=0.4, label='결합 효율 상위 30개', zorder=3)
ax.scatter([float(r['중원자수']) for r in L2], [float(r['결합효율LE']) for r in L2], s=40, color=ORG, edgecolor='white', linewidth=0.5, label='생성물 상위 30개 (4.2절)', zorder=4)
ax.scatter([float(r['중원자수']) for r in L1], [float(r['결합효율LE']) for r in L1], s=46, marker='D', color=BLUE, edgecolor='white', linewidth=0.5, label='본 흐름 30개 (3.3절)', zorder=4)
ax.axhline(med, color=INK2, linestyle='--', linewidth=1)
ax.set_ylim(0.15, 0.64); ax.set_xlim(9.5, 38.5)
ax.text(9.7, med - 0.006, '생성물 전체 중앙값 %.3f' % med, ha='left', va='top', fontsize=9.5, color=INK2)
n_out = int((le < 0.15).sum())
ax.set_xlabel('중원자(무거운 원자) 수', fontsize=11, color=INK2); ax.set_ylabel('결합 효율 (-도킹 점수 / 중원자 수)', fontsize=11, color=INK2)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
ax.legend(loc='upper center', fontsize=9.5, frameon=False, bbox_to_anchor=(0.5, -0.17), ncol=4, markerscale=1.2)
ax.set_title('결합 효율은 작은 분자에서 높다 — 순위로 뽑은 30개는 중간 크기 분자다', fontsize=12.5, weight='bold', color=INK, loc='left')
fig.tight_layout()
out = os.path.join(HERE, '..', 'figures', 'fig11.png')
fig.savefig(out, dpi=170, facecolor='white')
print('저장', os.path.normpath(out), os.path.getsize(out), 'med', round(med, 4), 'top30 HA med', float(np.median(ha[top])))
