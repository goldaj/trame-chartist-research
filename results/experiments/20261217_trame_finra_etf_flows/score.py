"""Score the fixed FINRA test only after closing the acquisition grid."""
import hashlib,json,sys
from datetime import date,timedelta
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

fp,bank=map(Path,sys.argv[1:3])
records=[json.loads(line) for line in fp.read_text().splitlines()]
expected=[]
d=date(2018,8,1)
while d<=date(2021,12,28):
 if d.weekday() in (1,3):expected.append(d.strftime('%Y%m%d'))
 d+=timedelta(days=1)
assert [r['date'] for r in records]==expected, 'acquisition grid is not yet closed'
z=np.load(bank);h=hashlib.sha256()
for k in z.files:h.update(k.encode());h.update(z[k].tobytes())
assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
i_by={int(t//86400):i for i,t in enumerate(z['t'])}
def dn(stamp):return int(np.datetime64(stamp,'D').astype(int))
Y20,Y21,Y22=map(dn,('2020-01-01','2021-01-01','2022-01-01'))
I=[];F=[];V=[]; statuses={}
for r in records:
 st=r['status'];statuses[st]=statuses.get(st,0)+1
 if st!='complete':continue
 d=date(int(r['date'][:4]),int(r['date'][4:6]),int(r['date'][6:]))
 close=dn((d+timedelta(days=3)).isoformat());assert close<Y22
 if close not in i_by:continue
 p=[r['rows'][s] for s in ('SPY','QQQ','GLD')]
 sv,qv,gv=(v['short']/v['total'] for v in p)
 assert len({v['market'] for v in p})==1
 F.append([sv,qv,gv,qv-sv,gv-sv]);V.append([np.log(v['total']) for v in p]);I.append(i_by[close])
I=np.array(I);t=z['t'][I]//86400;y=z['y'][I].astype(bool)
m0=z['additive'][I]-z['prior'][I];m1=z['daily'][I]-z['prior'][I]
A=m0>0;B=m1>0;D=A!=B;tr=t<Y20;te=~tr;ys=[t[te]<Y21,t[te]>=Y21]
x=np.c_[abs(m0),abs(m1),A];p0=A[te];truth=y[te]
arms={'TWIN':p0}
for k,v in [('margin',x),('volumes',np.c_[x,V]),('short_ratios',np.c_[x,F])]:
 choose=tr&D
 sc=StandardScaler().fit(v[choose])
 fit=LogisticRegression(C=1,max_iter=500).fit(sc.transform(v[choose]),(B==y)[choose])
 p=p0.copy()
 p[D[te]]=np.where(fit.predict_proba(sc.transform(v[te&D]))[:,1]>.5,B[te&D],A[te&D])
 arms[k]=p
def ba(p,q):
 return float(50*(p[q].mean()+(~p[~q]).mean()))
rng=np.random.default_rng(20261217);boot=[]
for _ in range(2000):
 out=[]
 for u in ys:
  ix=np.flatnonzero(u); n=len(ix)
  v=((rng.integers(0,n,(n+13)//14)[:,None]+np.arange(14))%n).ravel()[:n]
  out.extend(ix[v])
 boot.append(np.asarray(out))
def contrast(a,b):
 return dict(pooled=ba(a,truth)-ba(b,truth),
  year=[ba(a[g],truth[g])-ba(b[g],truth[g]) for g in ys],
  ci=np.quantile([ba(a[i],truth[i])-ba(b[i],truth[i]) for i in boot],[.025,.975]).tolist())
print(json.dumps(dict(journal_sha256=hashlib.sha256(fp.read_bytes()).hexdigest(),
 statuses=statuses,train=int(tr.sum()),monitor=int(te.sum()),monitor_year=[int(g.sum()) for g in ys],
 monitor_disagree=int((te&D).sum()),short_vs_volumes=contrast(arms['short_ratios'],arms['volumes']),
 arms={k:dict(ba=ba(p,truth),repairs=int(((p==truth)&(p0!=truth)).sum()),harms=int(((p!=truth)&(p0==truth)).sum()),
  versus_TWIN=contrast(p,p0)) for k,p in arms.items()}),indent=2))
