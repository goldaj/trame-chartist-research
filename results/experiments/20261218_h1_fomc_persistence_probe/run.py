import csv,hashlib,json,sys
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]); src=Path(sys.argv[2])
assert hashlib.sha256(p.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p) as z:t,y,cut,prior=(z[k] for k in ("t","y","cut","prior"))
moment=lambda x: int(np.datetime64(x.replace("Z",""),"s").astype("int64"))
start,stop=moment("2020-01-01"),moment("2022-01-01")
assert t.max()<stop and np.all(np.diff(t)>0)
loc={int(w):i for i,w in enumerate(t)}
t0=int(t[0]);y=y.astype(bool);ref=cut>prior
with src.open() as f:ev=list(csv.DictReader(f))
assert len(ev)==18
E=[(moment(r["nominal_utc"]),r["release_group"]) for r in ev]
all_windows={q+3600*k for q,_ in E for k in range(2,8)}
def cells(ds,steps):
 out=[]
 for a in ds:
    for k in steps:
      w=a+3600*k
      assert start<=w<stop and (w-t0)%3600==0
      pos=loc[w]; previous=loc[w-3600]
      out.append((y[pos],ref[pos],y[previous]))
 return np.array(out, dtype=bool).reshape((-1,3))
def summary(o):
 yy,b,p=o.T
 return dict(n=len(o),up=int(yy.sum()),cut_correct=int((yy==b).sum()),
  persist_correct=int((yy==p).sum()),repairs=int(((yy==p)&(yy!=b)).sum()),harms=int(((yy!=p)&(yy==b)).sum()))
Q={}
for name,es in [("all",E),("regular",[x for x in E if x[1]=="14h_local"]),("irregular",[x for x in E if x[1]=="irregular_clock"])]:
 q=[i for i,_ in es]
 c=sorted({x+d*86400 for x in q for d in (-14,-7,7,14)
    if np.datetime64(int(x),'s').astype('datetime64[Y]')==np.datetime64(int(x+d*86400),'s').astype('datetime64[Y]')
    and all(x+d*86400+k*3600 not in all_windows for k in range(2,8))})
 Q[name]={mode:dict(actual=summary(cells(q,range(2,2+n))),calendar=summary(cells(c,range(2,2+n)))) for mode,n in (("first",1),("six",6))}
print(json.dumps(Q,indent=2))
