from datetime import datetime
import hashlib,csv,sys,json
from pathlib import Path
from itertools import combinations
import numpy as np
from openpyxl import load_workbook
files=list(map(Path,sys.argv[1:5]))
pins=["6bd237336890067e23a4b81fb0b690a6b955477b74f0e71488859452ac27f450","8e895553dae7a2c7d0951abbffb50f921b98eeedf1e6766391cba91704d2db3f","b200656f995f9b833f2368957121ed56a19a906c2565355506421d95d489a6d2","54664782832f03ee3e2160f43a8b715742c8da73a7caed407bd4b9c714461d32"]
assert [hashlib.sha256(v.read_bytes()).hexdigest() for v in files]==pins
def equity(path):
    with path.open('rb') as f:
        R=load_workbook(f,read_only=True,data_only=True)['History'].values
        assert next(R)[:2]==('Trade Date','Index Value')
        return {d.date().isoformat():float(v) for d,v,*_ in R if isinstance(d,datetime) and v>0}
S={}
for row in csv.DictReader(files[0].open()):
    try:v=float(row['SP500'])
    except ValueError:continue
    if np.isfinite(v) and v>0:S[row['observation_date']]=v
Q=[S,equity(files[1]),equity(files[2]),dict(json.loads(files[3].read_text()))]
for f in Q:assert max(f)<"2022-01-01"
D=sorted(set.intersection(*(set(f) for f in Q)))
prev=[{b:a for a,b in zip(sorted(f),sorted(f)[1:])} for f in Q]
A=[]
for s,d in zip(D,D[1:]):
    if all(P[d]==s for P in prev):A.append([np.log(f[d]/f[s])*10000 for f in Q])
A=np.array(A);assert len(A)>1000
def decide(n,edges):
    ls=list(range(4));sign=tuple(int(np.sign(n[i]-n[j])) for i,j in edges)
    for (a,b),c in zip(edges,sign):
        if not c:
            x,y=ls[a],ls[b];ls=[x if j==y else j for j in ls]
    win=set(ls)
    for (a,b),c in zip(edges,sign):
        if c:win.discard(ls[b if c>0 else a])
    return sign,tuple(j for j,k in enumerate(ls) if k in win) if len(win)==1 else None
E=[(0,1),(1,2),(2,3)];G=dict(chain=E,star=[(0,j) for j in (1,2,3)],cycle=E+[(3,0)],twin=E+[(0,1)],full=list(combinations(range(4),2)))
out={}
for bp in (1,2,5):
    q=np.rint(A/bp).astype(int);O={}
    for k,H in G.items():
        v=[decide(x,H) for x in q];c=0
        for x,(_,g) in zip(q,v):
            if g is not None:assert g==tuple(np.flatnonzero(x==max(x)));c+=1
        O[k]=dict(certified=c,vocabulary=len({s for s,g in v}))
    assert O['twin']==O['chain'] and O['full']['certified']==len(A)
    out[bp]=O
print(json.dumps(dict(pins=pins,daily_intersection=len(D),same_interval=len(A),result=out),indent=2))
