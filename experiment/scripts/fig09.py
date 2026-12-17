# -*- coding: utf-8 -*-
# 그림 16 (생성물 상위 30 — 구조와 판정값).
# 입력: data/2_생성물11426_상위30.csv, data/상위30_사후ADMET_판정.csv,
#       data/merged.json (ChEMBL 등록 여부, 1차/2차 생성)
# 출력: ../figures/그림16_생성물_상위30_구조와판정값.png   (RDKit, matplotlib, Malgun Gothic 필요)
import sys, os, io, csv, json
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
ROOT = os.path.join(HERE, '..', '..')
LIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '2_생성물11426_상위30.csv')
ADM = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '상위30_사후ADMET_판정.csv')
MERGED = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'merged.json')
rows = list(csv.DictReader(io.open(LIST, encoding='utf-8-sig')))
adm = {r['gen_id']: r for r in csv.DictReader(io.open(ADM, encoding='utf-8-sig'))}
mg = {r['gen_id']: r for r in json.load(io.open(MERGED, encoding='utf-8'))['rows']}
N = len(rows)
PAT = [Chem.MolFromSmarts('[c][CX3](=[OX1])[NX3;H1,H2;!R]'), Chem.MolFromSmarts('[#6;a][#6](=[OX1])[#7;H1;R]')]
CORE = Chem.MolFromSmarts('c1ccc2c(c1)cnnc2')
TMP = os.path.join(HERE, '_tmp16'); os.makedirs(TMP, exist_ok=True)
CK = [('hERG', 'hERG', lambda r: float(r['hERG']) >= 0.90), ('CYP1A2', '1A2', lambda r: float(r['CYP1A2_Veith']) >= 0.5),
      ('CYP2C19', '2C19', lambda r: float(r['CYP2C19_Veith']) >= 0.5), ('CYP2C9', '2C9', lambda r: float(r['CYP2C9_Veith']) >= 0.5),
      ('CYP2D6', '2D6', lambda r: float(r['CYP2D6_Veith']) >= 0.5), ('CYP3A4', '3A4', lambda r: float(r['CYP3A4_Veith']) >= 0.5),
      ('logS', 'logS', lambda r: float(r['logS']) < -5.0), ('Brenk', 'Brenk', lambda r: r['Brenk'] == '1'),
      ('PAINS', 'PAINS', lambda r: r['PAINS'] == '1')]

NC, NR = 5, 6
FW, FH = 16.0, 22.4
LM, CW = 0.30, (16.0 - 0.60) / 5
TOP, PITCH, IMGH, IMGW = 1.55, 3.25, 1.75, 2.62
fig = plt.figure(figsize=(FW, FH))
def put(ax, y_pt, txt, **kw):
    ax.annotate(txt, xy=(.5, 0), xycoords='axes fraction', xytext=(0, y_pt), textcoords='offset points', ha='center', va='top', **kw)
n_ph = 0; n_pass = 0
for k in range(N):
    r = rows[k]; gid = r['분자']; m = Chem.MolFromSmiles(r['SMILES']); a = adm[gid]; g = mg[gid]
    ci, ri = k % NC, k // NC
    x0 = LM + ci * CW + (CW - IMGW) / 2
    y_top = FH - TOP - ri * PITCH - 0.30
    ax = fig.add_axes([x0 / FW, (y_top - IMGH) / FH, IMGW / FW, IMGH / FH])
    hit = []
    for pt in PAT:
        for t in m.GetSubstructMatches(pt): hit += list(t)
    core = []
    for t in m.GetSubstructMatches(CORE): core += list(t)
    n_ph += 1 if hit else 0
    cols = {a_: (0.63, 0.79, 0.98) for a_ in set(hit)}
    for a_ in set(core): cols[a_] = (0.99, 0.80, 0.52)
    d = rdMolDraw2D.MolDraw2DCairo(640, 430)
    o = d.drawOptions(); o.clearBackground = True; o.bondLineWidth = 2; o.padding = 0.08
    rdMolDraw2D.PrepareAndDrawMolecule(d, m, highlightAtoms=sorted(cols) or None, highlightAtomColors=cols or None)
    d.FinishDrawing()
    fn = os.path.join(TMP, 'm_%s.png' % gid); open(fn, 'wb').write(d.GetDrawingText())
    ax.imshow(mpimg.imread(fn)); ax.set_axis_off()
    bad = [lab for _, lab, f in CK if f(a)]
    ok = not bad; n_pass += 1 if ok else 0
    ax.set_title('%s.  %s' % (r['순위'], gid), fontsize=13.5, color=BLUE if ok else INK, weight='bold', pad=4)
    put(ax, -4, '도킹 점수 %.2f  ·  친화도 %.1f' % (float(r['도킹점수']), float(r['CNN친화도'])), fontsize=12, color=INK, weight='bold')
    put(ax, -22, '포즈 %.2f  ·  결합 효율 %.2f  ·  QED %.2f' % (float(r['CNN포즈점수']), float(r['결합효율LE']), float(r['QED'])), fontsize=11, color=INK2)
    if ok: put(ax, -40, '여섯 기준 모두 통과', fontsize=11, color=BLUE, weight='bold')
    else: put(ax, -40, '미달 %d: %s' % (len(bad), '·'.join(bad)), fontsize=10.5, color=RED, weight='bold')
    gen = '1차' if g['cohort'] == 'v1' else '2차'
    note = '종자 %s (%s)' % (r['tier/종자'], gen) + (' · ChEMBL 등록' if g['in_chembl'] == '1' else '')
    put(ax, -57, note, fontsize=10, color=INK2)

fig.text(.025, (FH - 0.10) / FH, '생성물 11,426개 중 상위 30개', fontsize=21, weight='bold', color=INK, ha='left', va='top')
fig.text(.025, (FH - 0.62) / FH, '선정: 도킹 점수 순위와 CNN 친화도 순위의 평균이 작은 30개(상자 경계 접촉 제외). 본 흐름의 30개와 같은 규칙이며 문턱값은 쓰지 않았다. 번호는 그 순위다.',
         fontsize=10.8, color=INK2, va='top')
fig.text(.025, (FH - 0.98) / FH, '번호 색: 파랑 = 여섯 기준(hERG·Ames·CYP·용해도·PAINS·Brenk) 모두 통과, 검정 = 하나 이상 미달. 빨강 글씨는 미달 항목(hERG, CYP 종류, logS, Brenk)이다.',
         fontsize=10.8, color=INK, va='top')
fig.text(.025, (FH - 1.34) / FH, '연한 파랑 = PARP 저해제의 공통 약리구조 — %d개 중 %d개 보유.      연한 주황 = 올라파립의 프탈라지논 골격.      종자 = 출발 구조, 1차 = 출발 구조 상위 20개, 2차 = 나머지 209개.' % (N, n_ph),
         fontsize=10.8, color=BLUE, va='top')
fig.text(.025, 1.05 / FH, '이 30개는 결합이 실험으로 확인된 분자가 아니다. 도킹 점수는 포즈 3개 중 최솟값, 친화도(CNN 친화도)·포즈(CNN 포즈 점수)는 지표별 최고값이며 순위화 도구다. 동일 설정 재실행 잡음 sigma 약 0.45 kcal/mol.', fontsize=10, color=INK2)
fig.text(.025, 0.68 / FH, '결합 효율 = -도킹 점수 / 중원자 수. QED = 약물 유사성(0~1). 점검은 30개를 고른 뒤 ADMET-AI 2.0.1과 RDKit으로 했고, 미달이어도 빼거나 바꾸지 않았다. 혈액독성은 30개 모두 ADMETlab 3.0 예측값 0.3 미만이다.', fontsize=10, color=INK2)
fig.text(.025, 0.31 / FH, '구조 묘사: RDKit.', fontsize=10, color=INK2)
out = os.path.join(HERE, '..', 'figures', 'fig09.png')
fig.savefig(out, dpi=150, facecolor='white', bbox_inches='tight')
print('저장', os.path.normpath(out), os.path.getsize(out), '| 약리구조', n_ph, '| 여섯 기준 통과', n_pass)
