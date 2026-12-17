# -*- coding: utf-8 -*-
# 그림 9 (본문 후보 30개와 난소암 유지요법 PARP 5종을 일반 후보 240만 개의 분포 위에 올려 놓는다).
# 입력: ..\6번_ADMET비교_상위30\ADMET분포_히스토그램.csv   (2_ADMET분포_계산.py: 240만 개의 분포)
#       ..\6번_ADMET비교_상위30\상위30_ADMET18항목_원값.csv  (1_ADMET비교_계산.py: 후보 30개의 값)
#       ..\6번_ADMET비교_상위30\ADMET비교_30개_표.csv        (항목별 중앙값)
#       final\PARP1_ADMET_실제선별_20261203\drug24_comparison.csv (유지요법 5종의 값)
# 출력: ../figures/그림09_ADMET분포_비교.png
import os, io, csv
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
matplotlib.rcParams['font.family'] = 'Malgun Gothic'
matplotlib.rcParams['axes.unicode_minus'] = False
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, '..', 'data')
DRUG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'drug24_comparison.csv')
INK = '#191919'; INK2 = '#6b6b6b'; BLUE = '#2379dd'; RED = '#e8474c'; GRAY = '#c8ccd2'; TINT = '#eef3fa'
rd = lambda p: list(csv.DictReader(io.open(p, encoding='utf-8-sig')))
hist = rd(os.path.join(D, 'ADMET분포_히스토그램.csv'))
top = rd(os.path.join(D, '상위30_ADMET18항목_원값.csv')); assert len(top) == 30
tab = {r['열']: r for r in rd(os.path.join(D, 'ADMET비교_30개_표.csv'))}
mnt = [r for r in rd(DRUG) if r['maintenance'] == '1']; assert len(mnt) == 5
# (열 이름, 이름, 좋은 방향, 관문 기준선 또는 None) — 위 두 줄은 선별에 쓰지 않은 항목, 아래 두 줄은 관문으로 쓴 항목
PANELS = [('Pgp_Broccatelli', 'P-gp 배출', -1, None, False), ('DILI', 'DILI 간손상', -1, None, False),
          ('Bioavailability_Ma', '생체이용률', +1, None, False), ('HIA_Hou', '장 흡수', +1, None, False),
          ('ClinTox', 'ClinTox 임상독성', -1, None, False), ('hERG', 'hERG 심장', -1, 0.90, True),
          ('AMES', 'Ames 돌연변이', -1, 0.80, True), ('CYP2C9_Veith', 'CYP2C9 억제', -1, 0.5, True),
          ('CYP2C19_Veith', 'CYP2C19 억제', -1, 0.5, True), ('CYP3A4_Veith', 'CYP3A4 억제', -1, 0.5, True),
          ('CYP2D6_Veith', 'CYP2D6 억제', -1, 0.5, True), ('CYP1A2_Veith', 'CYP1A2 억제', -1, 0.5, True)]
fig, axs = plt.subplots(3, 4, figsize=(13.4, 10.0))
fig.subplots_adjust(left=0.035, right=0.985, top=0.745, bottom=0.085, wspace=0.14, hspace=0.62)
for ax, (col, name, d, gate, used) in zip(axs.ravel(), PANELS):
    cnt = np.array([float(h[col]) for h in hist]); dens = cnt / cnt.sum() * 40       # 40칸, 합이 1인 분포를 평평하게 1이 되도록 환산
    edges = np.linspace(0, 1, 41)
    ymax = dens.max()
    if used: ax.add_patch(Rectangle((0, 0), 1, 1, transform=ax.transAxes, facecolor=TINT, edgecolor='none', zorder=0))
    ax.bar(edges[:-1], dens, width=1 / 40, align='edge', color=GRAY, linewidth=0, zorder=2)
    cand = np.array([float(r[col]) for r in top]); drg = np.array([float(r[col]) for r in mnt])
    ax.plot(cand, np.full(30, -0.10 * ymax), '|', color=BLUE, markersize=11, markeredgewidth=1.6, alpha=0.75, zorder=3)
    ax.plot(drg, np.full(5, -0.27 * ymax), 'o', color=RED, markersize=7.5, markeredgecolor='white', markeredgewidth=0.8, zorder=4)
    if gate is not None: ax.axvline(gate, color='#555', lw=1.0, ls=(0, (3, 2)), zorder=3)
    ax.set_xlim(0, 1); ax.set_ylim(-0.38 * ymax, ymax * 1.06)
    ax.set_yticks([]); ax.set_xticks([0, 0.5, 1]); ax.set_xticklabels(['0', '0.5', '1'], fontsize=9, color=INK2)
    ax.tick_params(length=0, pad=2)
    for s in ('top', 'right', 'left'): ax.spines[s].set_visible(False)
    ax.spines['bottom'].set_color('#d5d5d5')
    ax.set_title(('* ' if used else '') + name + ('  ↑' if d > 0 else '  ↓'), fontsize=11.6, weight='bold', color=INK, loc='left', pad=17)
    t = tab[col]
    ax.text(0, 1.045, '중앙값  후보 %.2f · 약 %.2f · 전체 %.2f' % (float(t['우리30_중앙값']), float(t['유지치료5_중앙값']), float(t['일반후보_중앙값'])),
            transform=ax.transAxes, fontsize=8.6, color=INK2, va='bottom')
fig.text(0.012, 0.962, '본문 후보 30개와 난소암 치료약의 ADMET 분포 비교', fontsize=18.5, weight='bold', color=INK)
fig.text(0.012, 0.930, '일반 후보 240만 개의 분포 위에 후보 30개와 난소암 유지요법 PARP 5종의 값을 올려 놓았다. 12개 항목은 모두 0~1 예측값이다.', fontsize=10.8, color=INK2)
lx, ly = 0.012, 0.885
fig.patches.append(Rectangle((lx, ly), 0.022, 0.020, transform=fig.transFigure, facecolor=GRAY, edgecolor='none')); fig.text(lx + 0.028, ly + 0.010, '일반 후보 240만 개의 분포', fontsize=10.4, va='center', color=INK)
fig.text(lx + 0.215, ly + 0.010, '|', fontsize=15, va='center', color=BLUE, weight='bold'); fig.text(lx + 0.226, ly + 0.010, '후보 30개 (한 줄이 한 분자)', fontsize=10.4, va='center', color=INK)
fig.text(lx + 0.425, ly + 0.010, '●', fontsize=11, va='center', color=RED); fig.text(lx + 0.440, ly + 0.010, '유지요법 PARP 5종 (올라파립·니라파립·루카파립·플루조파립·세나파립)', fontsize=10.4, va='center', color=INK)
fig.patches.append(Rectangle((lx, ly - 0.034), 0.022, 0.020, transform=fig.transFigure, facecolor=TINT, edgecolor='#cfd8e6')); fig.text(lx + 0.028, ly - 0.024, '* 후보를 고를 때 관문으로 쓴 항목 (점선 = 관문 기준)', fontsize=10.4, va='center', color=INK)
fig.text(lx + 0.425, ly - 0.024, '↑ 높을수록 좋음   ↓ 낮을수록 좋음', fontsize=10.4, va='center', color=INK)
fig.text(0.012, 0.028, 'ADMET-AI 2.0.1 출력. 0~1 값은 모델 점수이며 환자의 실제 발생 확률이 아니다. 관문으로 쓴 7항목에서 후보가 낮은 것은 선별의 결과이며 독립된 증거가 아니다. 유지요법 약 n=5로 통계적 유의성을 주장하지 않는다.',
         fontsize=9.2, color=INK2)
out = os.path.join(HERE, '..', 'figures', 'fig07.png')
fig.savefig(out, dpi=170, facecolor='white'); print('저장', os.path.abspath(out))
