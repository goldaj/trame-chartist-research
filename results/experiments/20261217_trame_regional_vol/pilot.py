"""Predeclared VXEEM/VXEFA relative implied-volatility pilot."""
import csv,hashlib,json,sys
from datetime import datetime
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

root,folder=map(Path,sys.argv[1:3])
def day(s):return int(np.datetime64(s,'D').astype(int))
Y17,Y20,Y21,Y22=map(day,('2017-01-01','2020-01-01','2021-01-01','2022-01-01'))
symbols=('VIX','VXEEM','VXEFA')
sources={}
for symbol in symbols:
 d={}; h=hashlib.sha256(); last=-1
 with (folder/f'{symbol}.csv').open(encoding='utf-8-sig',newline='') as f:
  header=next(f);h.update(header.encode());names=next(csv.reader([header]))
  assert names[0]=='DATE' and 'CLOSE' in names
  j=names.index('CLOSE')
  for line in f:
   row=next(csv.reader([line])); key=day(datetime.strptime(row[0],'%m/%d/%Y').date().isoformat())
   if key>=Y22:break
   assert key>last;last=key;h.update(line.encode())
   val=float(row[j]) if row[j] not in ('','.') else np.nan
   if np.isfinite(val) and val>0:d[key]=val
 sources[symbol]=(d,h.hexdigest())
common=np.array(sorted(set.intersection(*(set(d) for d,_ in sources.values()))))
assert min(common)<Y17 and max(common)>=Y22-2
lv=np.log(np.array([[sources[s][0][j] for s in symbols] for j in common]))
def test(name, sub, base_key, alt_key, step):
 p=root/sub/'private_predictions.npz';z=np.load(p)
 if name=='H1':
  assert hashlib.sha256(p.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
 else:
  f=hashlib.sha256()
  for k in z.files:f.update(k.encode());f.update(z[k].tobytes())
  assert f.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
 I=[];X0=[];X1=[]
 for i,t in enumerate(z['t']):
  assert t%step==0 and Y17<=t//86400<Y22
  o=(t-step)//86400;j=np.searchsorted(common,o-2,side='right')-1
  if j<1 or o-common[j]>5:continue
  assert 2<=o-common[j]<=5
  l=lv[j];r=l-lv[j-1];g=l[1]-l[2]
  I.append(i);X0.append([l[0],r[0],o-common[j]])
  X1.append([g,r[1]-r[2],g*l[0]])
 I=np.asarray(I);T=z['t'][I];Y=z['y'][I].astype(bool)
 s=z[base_key][I]-z['prior'][I];e=z[alt_key][I]-z['prior'][I]
 A=s>0;B=e>0;D=A!=B;tr=T//86400<Y20;te=~tr
 y=Y[te];tm=T[te];base=A[te];xs=np.c_[abs(s),abs(e),A]
 arms={'frozen':base}
 for k,x in [('margin',xs),('VIX',np.c_[xs,X0]),('regional',np.c_[xs,X0,X1])]:
  pick=tr&D
  sc=StandardScaler().fit(x[pick])
  reg=LogisticRegression(C=1,max_iter=500).fit(sc.transform(x[pick]),(B==Y)[pick])
  q=base.copy();q[D[te]]=np.where(reg.predict_proba(sc.transform(x[te&D]))[:,1]>.5,B[te&D],A[te&D])
  arms[k]=q
 ys=[tm//86400<Y21,tm//86400>=Y21];rng=np.random.default_rng(20261217);boot=[]
 if name=='H1':
  bins=[[np.flatnonzero(u&(tm//604800==w)) for w in np.unique(tm[u]//604800)] for u in ys]
  boot=[np.concatenate([g[w] for g in bins for w in rng.integers(len(g),size=len(g))]) for _ in range(2000)]
 else:
  for _ in range(2000):
   out=[]
   for u in ys:
    ix=np.flatnonzero(u); n=len(ix)
    z0=((rng.integers(0,n,(n+13)//14)[:,None]+np.arange(14))%n).ravel()[:n]
    out.extend(ix[z0])
   boot.append(np.asarray(out))
 def ba(p,q):
  return float((p[q].mean()+(~p[~q]).mean())*50)
 def contrast(p,q):
  return dict(pooled=ba(p,y)-ba(q,y),year=[ba(p[h],y[h])-ba(q[h],y[h]) for h in ys],
   ci=np.quantile([ba(p[j],y[j])-ba(q[j],y[j]) for j in boot],[.025,.975]).tolist())
 return dict(train=int(tr.sum()),monitor=int(te.sum()),monitor_year=[int(h.sum()) for h in ys],
  monitor_disagree=int((te&D).sum()),results={k:dict(ba=ba(p,y),year=[ba(p[h],y[h]) for h in ys],
  repairs=int(((p==y)&(base!=y)).sum()),harms=int(((p!=y)&(base==y)).sum()),versus_frozen=contrast(p,base))
  for k,p in arms.items()},regional_vs_VIX=contrast(arms['regional'],arms['VIX']))
print(json.dumps(dict(pre2022_prefix_hashes={s:h for s,(_,h) in sources.items()},
 H1=test('H1','exotic115','cut','min15',3600),J1=test('J1','daily39','additive','daily',86400)),indent=2))
