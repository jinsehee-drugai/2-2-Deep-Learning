# -*- coding: utf-8 -*-
import json,io,csv,sys,os,random,collections
sys.stdout.reconfigure(encoding='utf-8',errors='replace')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
from matplotlib import font_manager
from matplotlib.lines import Line2D
for c in ('Malgun Gothic','NanumGothic','Gulim'):
    if any(c==f.name for f in font_manager.fontManager.ttflist):
        matplotlib.rcParams['font.family']=c; break
matplotlib.rcParams['axes.unicode_minus']=False
INK,INK2,BLUE,ORG,GREY='#1c1c1c','#6b6b6b','#1f6fb4','#d97400','#9a9a9a'
rank={r['id']:i+1 for i,r in enumerate(csv.DictReader(
    io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '기존230_친화도순_전체_20261215.csv'),encoding='utf-8-sig')))}
R=json.load(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'merged.json'),encoding='utf-8'))['rows']
TOP30={r['분자'] for r in csv.DictReader(io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '2_생성물11426_상위30.csv'),encoding='utf-8-sig'))}
assert len(TOP30)==30 and TOP30<={r['gen_id'] for r in R}
TH=dict(aff=-12.0,score=0.90,cnnaff=7.8,edge=1.0)
strong=collections.Counter(); final=collections.Counter(); nmol=collections.Counter(); mur=collections.defaultdict(set)
for r in R:
    s=r['seed']; nmol[s]+=1; mur[s].add(r['murcko'])
    if r['aff']<=TH['aff']: strong[s]+=1
    if r['gen_id'] in TOP30: final[s]+=1
seeds=sorted(nmol,key=lambda s:rank[s]); K=len(seeds)
TS,TF=sum(strong.values()),sum(final.values())
cs=np.cumsum([strong[s] for s in seeds])/TS*100
cf=np.cumsum([final[s] for s in seeds])/TF*100
RNG=random.Random(20261215); M=400
A=np.zeros((M,K))
for d in range(M):
    o=RNG.sample(seeds,K); A[d]=np.cumsum([strong[s] for s in o])/TS*100
mu,sd=A.mean(0),A.std(0)
ov=sum(len(v) for v in mur.values()); U=len(set().union(*mur.values()))
assert TF==30
print(f'강한 {TS} · 상위30 {TF} · 순위순 k=20 → 강한 {cs[19]:.1f}% 최종 {cf[19]:.1f}% · 무작위 k=20 → {mu[19]:.1f}%')

fig,(a1,a2)=plt.subplots(1,2,figsize=(16.6,6.9))
ks=np.arange(1,K+1)
a1.fill_between(ks,mu-sd,mu+sd,color=GREY,alpha=.22,lw=0,zorder=1)
a1.plot(ks,mu,'-',color=GREY,lw=2.0,zorder=3)
a1.plot(ks,cs,'-',color=BLUE,lw=2.6,zorder=4)
a1.plot(ks,cf,'-',color=ORG,lw=2.2,ds='steps-post',zorder=5)
a1.axvline(20,color='#bbb',lw=1.0,ls=':',zorder=2)
a1.plot([20],[cf[19]],'o',ms=8,color=ORG,zorder=7)
a1.plot([20],[mu[19]],'o',ms=7,color=GREY,zorder=7)
a1.annotate('앞에서 20개만 써도\n생성물 상위 30개의 %.0f%%'%cf[19],xy=(20,cf[19]),xytext=(52,34),
            fontsize=10.6,color=ORG,weight='bold',linespacing=1.5,ha='left',va='center',
            arrowprops=dict(arrowstyle='->',color=ORG,lw=1.1,shrinkA=2,shrinkB=4))
a1.annotate('아무 20개나 고르면 %.0f%%'%mu[19],xy=(20,mu[19]),xytext=(52,16),
            fontsize=10.6,color='#6f6f6f',weight='bold',ha='left',va='center',
            arrowprops=dict(arrowstyle='->',color=GREY,lw=1.1,shrinkA=2,shrinkB=4))
a1.legend(handles=[Line2D([],[],color=ORG,lw=2.2,label='생성물 상위 30개 (순위 좋은 출발 구조부터)'),
                   Line2D([],[],color=BLUE,lw=2.6,label='강한 후보 382개 (순위 좋은 출발 구조부터)'),
                   Line2D([],[],color=GREY,lw=2.0,label='강한 후보 (무작위 순서, 400회 평균 ± s.d.)')],
          fontsize=9.6,loc='lower right',frameon=False)
a1.set_xlabel('쓴 출발 구조 수',fontsize=11.4,color=INK)
a1.set_ylabel('전체의 몇 %를 건졌는가',fontsize=11.4,color=INK)
a1.set_title('좋은 출발 구조를 먼저 쓰면 20개로 절반 넘게 건진다',fontsize=13.4,weight='bold',color=INK,pad=10)
a1.set_xticks([1,20,50,100,150,229]); a1.set_xlim(0,K+6); a1.set_ylim(0,104)
a1.grid(alpha=.22,lw=.7); [a1.spines[x].set_visible(False) for x in ('top','right')]

rk=[rank[s] for s in seeds]; vs=[strong[s] for s in seeds]
a2.bar(rk,vs,color=[BLUE if rank[s]<=21 else ORG for s in seeds],width=1.0)
f=sum(v for s,v in zip(seeds,vs) if rank[s]<=21); b=sum(v for s,v in zip(seeds,vs) if rank[s]>21)
a2.plot([2,21],[f/20]*2,'-',color=BLUE,lw=2.8,zorder=5)
a2.plot([22,230],[b/209]*2,'-',color=ORG,lw=2.8,zorder=5)
a2.legend(handles=[Line2D([],[],color=BLUE,lw=2.8,label='앞 20개 (2~21위) 평균 %.1f'%(f/20)),
                   Line2D([],[],color=ORG,lw=2.8,label='뒤 209개 (22~230위) 평균 %.1f'%(b/209))],
          fontsize=10.2,loc='upper right',frameon=False)
a2.set_xlabel('출발 구조의 순위 (230개 중 도킹 점수 순)',fontsize=11.4,color=INK)
a2.set_ylabel('강한 후보 수 (도킹 점수 <= -12)',fontsize=11.4,color=INK)
a2.set_title('그래도 뒤쪽에 좋은 출발 구조가 드문드문 있다',fontsize=13.4,weight='bold',color=INK,pad=10)
a2.set_xticks([2,21,50,100,150,230]); a2.set_xlim(0,232)
a2.grid(axis='y',alpha=.22,lw=.7); [a2.spines[x].set_visible(False) for x in ('top','right')]
a2.text(.995,.80,'뒤 209개는 앞 20개의 %.0f%% 밖에 못 낸다'%(100*(b/209)/(f/20)),transform=a2.transAxes,
        ha='right',va='top',fontsize=11.4,color=ORG,weight='bold')

fig.suptitle('출발 구조 수는 충분했는가 - 229개 전수로 다시 측정',fontsize=18.4,weight='bold',color=INK,x=.026,ha='left',y=.986)
fig.text(.026,.930,'생성물 11,426개가 어느 출발 구조에서 왔는지 기록돼 있어, 출발 구조를 하나씩 더해 가며 무엇을 더 건지는지 되짚어 잴 수 있다. 왼쪽은 쌓인 양, 오른쪽은 출발 구조 하나하나의 수확.',
         fontsize=10.8,color=INK2,va='top')
fig.tight_layout(rect=[0.020,.062,.986,.906]); fig.subplots_adjust(wspace=.20)
for e in ('png',):
    p=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures', 'fig12.png')
    fig.savefig(p,dpi=180 if e=='png' else None,facecolor='white')
    print('저장',p,os.path.getsize(p),'B')
