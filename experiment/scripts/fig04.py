# -*- coding: utf-8 -*-
# 그림 8 (290만 개에서 상위 30개까지 — 단계별 남은 수와 제외 이유). 본 흐름만 그린다(분자 생성은 별도 장).
# 단계별 수는 이전 그림 8의 왼쪽 단계와 같다. 424 -> 292 -> 291 -> 30 은 data/\세목록_선정.py 의 결과다.
# 출력: ../figures/그림08_290만개에서_상위30까지.png
import sys, os
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle, FancyBboxPatch
for c in ('Malgun Gothic', 'NanumGothic', 'Gulim'):
    if any(c == f.name for f in font_manager.fontManager.ttflist):
        matplotlib.rcParams['font.family'] = c; break
matplotlib.rcParams['axes.unicode_minus'] = False
INK = '#191919'; INK2 = '#6b6b6b'; BLUE = '#1757ac'; NAVY = '#0f3d7a'; GREYB = '#c9c9c9'

# (이름, 남은 수, 모델 표시, 종류, 앞 단계에서 빠진 수, 빠진 이유)
S = [('ChEMBL 37 전체 구조', '2,897,819', '', 'rule', None, None),
     ('고유 구조', '2,773,374', '', 'rule', '-124,445', '같은 구조 통합'),
     ('1차 물성 (Lipinski 위반 ≤ 1)', '2,400,868', '', 'rule', '-372,506', 'MW·logP·HBD·HBA 범위 밖'),
     ('일반 후보', '2,399,751', '', 'rule', '-1,117', '구조 오류 225 · 기준 물질 892 분리 보존'),
     ('독성 2조건 통과', '1,934,992', 'ADMET-AI 2.0.1', 'model', '-464,759', 'hERG ≥ 0.90 또는 Ames ≥ 0.80'),
     ('CYP 억제 5종 통과', '577,991', 'ADMET-AI 2.0.1', 'model', '-1,357,001', 'CYP 5종 중 하나라도 ≥ 0.5'),
     ('혈액독성 0.3 미만', '198,217', 'ADMETlab 3.0', 'model', '-379,774', '혈액독성 ≥ 0.3 (기술검토 422개 별도 보존)'),
     ('도킹 성공', '125,120', 'GNINA 1.3.3', 'model', '-73,097', '탈락이 아님 — 대부분 입체 정보 부족으로 미실행'),
     ('두 점수 동시 상위 5%', '1,609', 'GNINA 1.3.3', 'model', '-123,511', '도킹 점수 ∩ CNN 친화도 상위 5% 밖'),
     ('2차 물성 (위반 0 + Veber)', '650', '', 'rule', '-959', 'Lipinski 위반 있음 · TPSA > 140 · 회전결합 > 10'),
     ('골격 군집 대표', '424', '', 'rule', '-226', '같은 골격은 결합 효율 최고 1개만'),
     ('구조 경고 없음', '292', '', 'rule', '-132', 'PAINS 또는 Brenk 구조 경고가 있는 후보'),
     ('상자 경계 확인', '291', '', 'rule', '-1', '경계 여유 ≤ 0 Å (포즈가 상자 밖으로 나갔을 가능성)'),
     ('상위 30', '30', '', 'final', '-261', '도킹 점수 순위와 CNN 친화도 순위의 평균이 작은 순')]
n = len(S)
FW, FH = 9.6, 12.0
fig = plt.figure(figsize=(FW, FH))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, FW); ax.set_ylim(0, FH); ax.axis('off')
ax.text(0.30, FH - 0.38, '290만 개에서 상위 30개까지 — 거른 단계와 뽑은 단계', fontsize=17, weight='bold', color=INK, va='center')
ax.text(0.30, FH - 0.84, '상자 안 숫자는 그 단계에 남은 수이고, 화살표 옆은 빠진 수와 이유다.', fontsize=10, color=INK2, va='center')
ax.text(0.30, FH - 1.14, '파란 테두리는 딥러닝 모델이 거른 단계, 회색 테두리는 규칙·계산으로 거른 단계, 진한 파랑은 순위로 뽑은 단계다.', fontsize=10, color=INK2, va='center')
BX, BW, BH = 0.55, 5.6, 0.40
GAP = 0.245
top = FH - 1.75 - 0.40
for i, (nm, num, mdl, kind, drop, why) in enumerate(S):
    y = top - i * (BH + GAP)
    if i > 0:
        ax.annotate('', xy=(BX + 0.45, y + BH + 0.004), xytext=(BX + 0.45, y + BH + GAP - 0.004), arrowprops=dict(arrowstyle='-|>', color='#999', lw=1.1, mutation_scale=9))
        ax.text(BX + 0.70, y + BH + GAP / 2, drop, fontsize=9.6, color='#555', weight='bold', va='center')
        ax.text(BX + 1.75, y + BH + GAP / 2, why, fontsize=9.2, color=INK2, va='center')
    if kind == 'final':
        ax.add_patch(Rectangle((BX, y), BW, BH, facecolor=NAVY, edgecolor=NAVY, lw=1.2))
        tc, nc = 'white', 'white'
    else:
        ec = BLUE if kind == 'model' else GREYB
        fc = '#eef3fb' if kind == 'model' else 'white'
        ax.add_patch(Rectangle((BX, y), BW, BH, facecolor=fc, edgecolor=ec, lw=1.6 if kind == 'model' else 1.1))
        tc, nc = INK, INK
    ax.text(BX + 0.14, y + BH / 2, nm, fontsize=11.2, color=tc, va='center', weight='bold' if kind == 'final' else 'normal')
    ax.text(BX + BW - 0.14, y + BH / 2, num, fontsize=13.5, color=nc, va='center', ha='right', weight='bold')
    if mdl:
        ax.text(BX + BW + 0.18, y + BH / 2, mdl, fontsize=10, color=BLUE, va='center')
# 424 / 상위 30 강조
yy = top - 10 * (BH + GAP)
ax.text(BX + BW + 0.18, yy + BH / 2, '후보', fontsize=10.2, color=NAVY, va='center', weight='bold')
yy = top - 13 * (BH + GAP)
ax.text(BX + BW + 0.18, yy + BH / 2, '3장 최종 후보 (그림 6)', fontsize=10.2, color=NAVY, va='center', weight='bold')
# 범례
ly = 0.95
ax.add_patch(Rectangle((0.55, ly), 0.34, 0.17, facecolor='#eef3fb', edgecolor=BLUE, lw=1.6)); ax.text(0.99, ly + 0.085, '딥러닝 모델로 거른 단계', fontsize=9.8, color=INK2, va='center')
ax.add_patch(Rectangle((3.15, ly), 0.34, 0.17, facecolor='white', edgecolor=GREYB, lw=1.1)); ax.text(3.59, ly + 0.085, '규칙·계산으로 거른 단계', fontsize=9.8, color=INK2, va='center')
ax.add_patch(Rectangle((5.75, ly), 0.34, 0.17, facecolor=NAVY, edgecolor=NAVY)); ax.text(6.19, ly + 0.085, '순위로 뽑은 단계', fontsize=9.8, color=INK2, va='center')
ax.text(0.30, 0.45, '상위 30개는 결합이 실험으로 확인된 분자가 아니다. 도킹 점수는 결합 예측이고, 혈액독성 0.3 미만은 계산 자원 제약에서 나온 운영 기준이다.',
        fontsize=8.6, color=INK2, va='center')
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures', 'fig04.png')
fig.savefig(out, dpi=170, facecolor='white')
print('저장', os.path.normpath(out), os.path.getsize(out), 'B')
