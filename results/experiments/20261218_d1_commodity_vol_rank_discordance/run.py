"""Lagged commodity vs equity volatility percentile discordance."""
import csv,hashlib,io,json,sys
from datetime import datetime
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

bank,folder=map(Path,sys.argv[1:3])
z=np.load(bank);fingerprint=hashlib.sha256()
for k in z.files:fingerprint.update(k.encode());fingerprint.update(z[k].tobytes())
assert fingerprint.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
def day(s):return int(np.datetime64(s,'D').astype(int))
Y17,Y20,Y21,Y22=map(day,('2017-01-01','2020-01-01','2021-01-01','2022-01-01'))
sources={}
for symbol in ('VIX','GVZ','OVX'):
 p=folder/f'{symbol}.csv'; d={}; h=hashlib.sha256(); last=-1
 with p.open(encoding='utf-8-sig',newline='') as f:
  header=next(f);h.update(header.encode());names=next(csv.reader([header]))
  assert names[0]=='DATE' and ('CLOSE' in names or symbol in names)
  j=names.index('CLOSE' if 'CLOSE' in names else symbol)
  for line in f:
   row=next(csv.reader([line])); key=day(datetime.strptime(row[0],'%m/%d/%Y').date().isoformat())
   if key>=Y22:break
   assert key>last;last=key;h.update(line.encode())
   val=float(row[j]) if row[j] not in ('','.') else np.nan
   if np.isfinite(val) and val>0:d[key]=val
 sources[symbol]=(d,h.hexdigest())
common=np.array(sorted(set.intersection(*(set(d) for d,_ in sources.values()))))
assert min(common)<Y17 and max(common)>=Y22-2
lv=np.log(np.array([[sources[s][0][j] for s in ('VIX','GVZ','OVX')] for j in common]))
def percentiles(lv):
 out=np.full_like(lv,np.nan)
 for j in range(20,len(lv)):
  out[j]=((lv[j-20:j]<lv[j]).sum(0)+.5*(lv[j-20:j]==lv[j]).sum(0))/20
 return out
R=percentiles(lv)
def token(j):
 a=R[j-2:j+1]
 diff=a[:,1:]-a[:,:1]
 z=np.where(diff>.25,1,np.where(diff<-.25,-1,0))
 return np.r_[z[-1],np.prod(z==z[-1:],axis=0)*z[-1]]
I=[];X0=[];X1=[];X2=[];AGE=[]
for i,t in enumerate(z['t']):
 assert t%86400==0 and Y17<=t//86400<Y22
 o=t//86400-1
 j=np.searchsorted(common,o-2,side='right')-1
 if j<27 or o-common[j]>5:continue
 assert 2<=o-common[j]<=5
 a=lv[j]; b=lv[j]-lv[j-1]; age=o-common[j]
 I.append(i);X0.append([a[0],b[0],age]);X1.append(token(j));X2.append(token(j-5));AGE.append(age)
I=np.asarray(I);T=z['t'][I]//86400;Y=z['y'][I].astype(bool)
s=z['additive'][I]-z['prior'][I];e=z['daily'][I]-z['prior'][I]
A=s>0;B=e>0;D=A!=B;tr=T<Y20;te=~tr
y=Y[te];tm=T[te];base=A[te];xs=np.c_[abs(s),abs(e),A]
arms={'TWIN':base}
for k,x in [('margin',xs),('VIX',np.c_[xs,X0]),('rank_discordance',np.c_[xs,X0,X1]),('stale_rank_control',np.c_[xs,X0,X2])]:
 pick=tr&D
 sc=StandardScaler().fit(x[pick])
 reg=LogisticRegression(C=1,max_iter=500).fit(sc.transform(x[pick]),(B==Y)[pick])
 q=base.copy();q[D[te]]=np.where(reg.predict_proba(sc.transform(x[te&D]))[:,1]>.5,B[te&D],A[te&D])
 arms[k]=q
ys=[tm<Y21,tm>=Y21];rng=np.random.default_rng(20261217);boot=[]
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
print(json.dumps(dict(pre2022_prefix_hashes={s:h for s,(_,h) in sources.items()},
 train=int(tr.sum()),monitor=int(te.sum()),monitor_year=[int(h.sum()) for h in ys],monitor_disagree=int((te&D).sum()),
 results={k:dict(ba=ba(p,y),year=[ba(p[h],y[h]) for h in ys],
  repairs=int(((p==y)&(base!=y)).sum()),harms=int(((p!=y)&(base==y)).sum()),versus_TWIN=contrast(p,base))
  for k,p in arms.items()},discordance_vs_VIX=contrast(arms['rank_discordance'],arms['VIX'])),indent=2))

