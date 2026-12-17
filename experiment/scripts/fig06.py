# -*- coding: utf-8 -*-
# 그림 11 (기존 후보 상위 30 — 구조와 판정값). 입력: data/1_기존292_상위30.csv
# 출력: ../figures/그림11_기존후보_상위30_구조와판정값.png   (RDKit, matplotlib, Malgun Gothic 필요)
import sys, os, io, csv
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.image as mpimg
from matplotlib import font_manager
from rdkit import Chem, RDLogger
from rdkit.Chem.Draw import rdMolDraw2D
RDLogger.DisableLog('rdApp.*')
for c in ('Malgun Gothic', 'NanumGothic', 'Gulim'):
    if any(c == f.name for f in font_manager.fontManager.ttflist):
        matplotlib.rcParams['font.family'] = c; break
matplotlib.rcParams['axes.unicode_minus'] = False
INK = '#191919'; INK2 = '#5f5f5f'; BLUE = '#1757ac'; ORG = '#e08214'; RED = '#c0392b'
HERE = os.path.dirname(os.path.abspath(__file__))
LIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '1_기존292_상위30.csv')
B424 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '최종후보_424개_용해도포함_20261213.csv')
fl = {}
for r in csv.DictReader(io.open(B424, encoding='utf-8-sig')):
    fl[r['parent'] or r['structure']] = r['flags']
rows = list(csv.DictReader(io.open(LIST, encoding='utf-8-sig')))
N = len(rows)
PAT = [Chem.MolFromSmarts('[c][CX3](=[OX1])[NX3;H1,H2;!R]'), Chem.MolFromSmarts('[#6;a][#6](=[OX1])[#7;H1;R]')]
CORE = Chem.MolFromSmarts('c1ccc2c(c1)cnnc2')
TMP = os.path.join(HERE, '_tmp15'); os.makedirs(TMP, exist_ok=True)

NC, NR = 5, 6
FW, FH = 16.0, 22.4
LM, CW = 0.30, (16.0 - 0.60) / 5          # 왼쪽 여백, 칸 너비(인치)
TOP, PITCH, IMGH, IMGW = 1.55, 3.25, 1.75, 2.62
fig = plt.figure(figsize=(FW, FH))
def put(ax, y_pt, txt, **kw):
    ax.annotate(txt, xy=(.5, 0), xycoords='axes fraction', xytext=(0, y_pt), textcoords='offset points', ha='center', va='top', **kw)
for k in range(N):
    r = rows[k]; m = Chem.MolFromSmiles(r['SMILES'])
    ci, ri = k % NC, k // NC
    x0 = LM + ci * CW + (CW - IMGW) / 2
    y_top = FH - TOP - ri * PITCH - 0.30
    ax = fig.add_axes([x0 / FW, (y_top - IMGH) / FH, IMGW / FW, IMGH / FH])
    hit = []
    for pt in PAT:
        for t in m.GetSubstructMatches(pt): hit += list(t)
    core = []
    for t in m.GetSubstructMatches(CORE): core += list(t)
    cols = {a_: (0.63, 0.79, 0.98) for a_ in set(hit)}
    for a_ in set(core): cols[a_] = (0.99, 0.80, 0.52)
    d = rdMolDraw2D.MolDraw2DCairo(640, 430)
    o = d.drawOptions(); o.clearBackground = True; o.bondLineWidth = 2; o.padding = 0.08
    rdMolDraw2D.PrepareAndDrawMolecule(d, m, highlightAtoms=sorted(cols) or None, highlightAtomColors=cols or None)
    d.FinishDrawing()
    fn = os.path.join(TMP, 'm_%s.png' % r['분자']); open(fn, 'wb').write(d.GetDrawingText())
    ax.imshow(mpimg.imread(fn)); ax.set_axis_off()
    tier = r['tier/종자']; flags = fl.get(r['분자'], '')
    col = BLUE if tier == 'A' else (INK if tier == 'B' else ORG)
    ax.set_title('%s.  %s' % (r['순위'], r['분자']), fontsize=13.5, color=col, weight='bold', pad=4)
    put(ax, -4, '도킹 점수 %.2f  ·  친화도 %.1f' % (float(r['도킹점수']), float(r['CNN친화도'])), fontsize=12, color=INK, weight='bold')
    put(ax, -22, '포즈 %.2f  ·  결합 효율 %.2f  ·  QED %.2f' % (float(r['CNN포즈점수']), float(r['결합효율LE']), float(r['QED'])), fontsize=11, color=INK2)
    logs = float(r['logS']) if r['logS'] not in ('', None) else None
    low = logs is not None and logs < -5.0
    put(ax, -40, 'logS %.1f' % logs if logs is not None else 'logS -', fontsize=11, color=RED if low else INK2, weight='bold' if low else 'normal')
    note = 'tier %s' % tier
    if 'tier2_NH_assumption' in flags: note += ' · N-H 배열 가정'
    if 'box_edge' in flags: note += ' · 경계 접촉'
    put(ax, -57, note, fontsize=11, color=col, weight='bold')

n_ph = sum(1 for r in rows if r['약리구조'] == '1')
n_low = sum(1 for r in rows if r['logS'] not in ('', None) and float(r['logS']) < -5.0)
fig.text(.025, (FH - 0.10) / FH, '기존 후보 424개 중 상위 30개', fontsize=21, weight='bold', color=INK, ha='left', va='top')
fig.text(.025, (FH - 0.62) / FH, '선정: 구조 경고(PAINS·Brenk)가 없는 292개에서 도킹 점수 순위와 CNN 친화도 순위의 평균이 작은 30개. 문턱값을 쓰지 않고 순위만 썼다. 번호는 그 순위다.',
         fontsize=10.8, color=INK2, va='top')
fig.text(.025, (FH - 0.98) / FH, '번호 색: 파랑 = tier A, 검정 = tier B, 주황 = tier C(도킹 입력에 N-H 배열 가정이 들어감).  빨강 logS = 용해도 예측이 -5.0 미만.',
         fontsize=10.8, color=INK, va='top')
fig.text(.025, (FH - 1.34) / FH, '연한 파랑 = PARP 저해제의 공통 약리구조(방향족 카복사미드 또는 융합 락탐 N-H) — %d개 중 %d개 보유.      연한 주황 = 올라파립의 프탈라지논 골격.' % (N, n_ph),
         fontsize=10.8, color=BLUE, va='top')
fig.text(.025, 1.05 / FH, '이 30개는 결합이 실험으로 확인된 분자가 아니다. 도킹 점수는 포즈 3개 중 최솟값, 친화도(CNN 친화도)·포즈(CNN 포즈 점수)는 지표별 최고값이며 순위화 도구다. 동일 설정 재실행 잡음 sigma 약 0.45 kcal/mol.', fontsize=10, color=INK2)
fig.text(.025, 0.68 / FH, '결합 효율 = -도킹 점수 / 중원자 수. QED = 약물 유사성(0~1, 클수록 약물 같음). logS = ADMET-AI의 용해도 예측.  혈액독성은 424개 모두 ADMETlab 3.0 예측값 0.3 미만이다.', fontsize=10, color=INK2)
fig.text(.025, 0.31 / FH, '구조 묘사: RDKit.', fontsize=10, color=INK2)
out = os.path.join(HERE, '..', 'figures', 'fig06.png')
fig.savefig(out, dpi=150, facecolor='white', bbox_inches='tight')
print('저장', os.path.normpath(out), os.path.getsize(out), 'B', '| 약리구조', n_ph, 'logS<-5', n_low)
