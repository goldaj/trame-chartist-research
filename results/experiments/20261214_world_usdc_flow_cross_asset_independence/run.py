import sys,json,hashlib,zipfile,io,csv
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
from scipy.stats import rankdata
pins={}
def read(root,slug,extra=None):
 out={};files=list(root.glob(slug+'-1h-2021-??.zip'))
 if extra:files.append(extra)
 assert len(files)==12
 for f in files:
  h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and hashlib.sha256(f.read_bytes()).hexdigest()==h and n not in pins
  pins[n]=h
  with zipfile.ZipFile(f) as z:
   for row in csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]))):
    if row[0]=='open_time':continue
    k,cl=int(row[0]),int(row[6]); assert 1609459200000<=k<1640995200000 and cl<1640995200000 and k%3600000==0
    if cl-k!=3599999:continue
    hi,lo,b,buy=[float(row[j]) for j in (2,3,5,9)]
    if not b>0:continue
    assert 0<=buy<=b and k//1000 not in out
    out[k//1000]=[np.log(b),2*buy/b-1,int(max(abs(hi-1),abs(lo-1))<.00010000001)]
 return out
d,e,f,g,j=map(Path,sys.argv[1:]);sets=[read(d,'USDCUSDT'),read(e,'BTCUSDT'),read(f,'ETHUSDT',j),read(g,'PAXGUSDT')]
joint=sorted(set.intersection(*(set(d) for d in sets)))
T=np.array(joint);X=np.array([[d[k] for d in sets] for k in joint])
days=T//86400;hour=(T//3600)%24
mon=T.astype('datetime64[s]').astype('datetime64[M]')
rank=np.zeros_like(X[:,:,:2])
for m in np.unique(mon):
 ids=np.flatnonzero(mon==m);rank[ids]=rankdata(X[ids,:,:2],axis=0)/(len(ids)+1)
near=X[:,0,2]==1
pos={k:i for i,k in enumerate(T)};L=np.array([pos.get(k-86400,-1) for k in T]);S=L>=0
# month ranking removes month level; hour de-meaning is descriptive and uses all 2021.
adj=rank.copy()
for h in range(24):
 sel=hour==h;adj[sel]-=rank[sel].mean(0)
def measure(A,F):
 return [np.corrcoef(A,F[:,j])[0,1] for j in range(3)]
out=dict(all_joint=len(T),near_hours=int(sum(near)),near_days=int(np.unique(days[near]).size),lag_pairs=int(sum(S)),pins=pins,arms={})
for mode,s in [('all',np.ones(len(T),bool)),('quiet',near)]:
 row={}
 for j,k in enumerate(('log_volume','flow')):
  row[k]={'rank':measure(rank[s,0,j],rank[s,1:,j]),'adj_hour':measure(adj[s,0,j],adj[s,1:,j]),'lag_others':measure(adj[s&S,0,j],adj[L[s&S],1:,j])}
 out['arms'][mode]=row
print(json.dumps(out))
