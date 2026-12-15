from pathlib import Path
from decimal import Decimal
from collections import Counter
import csv,hashlib,sys,json
import numpy as np
DAY=86400
raw=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(raw).hexdigest()=="2a1cd3bb7b3d82191b4a54a52354a9e8a53e8f3344adbcd03fd48532e0b9562b"
s=raw.decode();i=s.index("SERIES_CODE,")
D={k:{} for k in ("FXERD01","FXERD04")}
for z in csv.DictReader(s[i:].splitlines()):
    k=z["SERIES_CODE"];d=z["SURVEY_DATES"];v=z["VALUES"]
    assert d<"20220101" and len(d)==8
    if v=="null":continue
    stamp=int(np.datetime64(d[:4]+"-"+d[4:6]+"-"+d[6:],"s").astype(int))
    assert stamp not in D[k];D[k][stamp]=Decimal(v)
T=np.array(sorted(D["FXERD01"].keys()&D["FXERD04"].keys()))
assert len(T)==2937
def changes(rows):
    a=b=None;last2=last1=0;H=[];F=[]
    for j,(x,y) in enumerate(rows):
        if (x,y)!=(a,b):last2=j
        if y!=b:last1=j
        H.append((last2,last1))
        F.append((x!=a,y!=b))
        a,b=x,y
    return np.array(H),F
assert changes([(1,2),(3,2),(3,2)])[0].tolist()==[[0,0],[1,0],[1,0]]
A,F=changes([(D["FXERD01"][t],D["FXERD04"][t]) for t in T])
f=Path("daily39/private_predictions.npz")
assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
with np.load(f) as z:t=z["t"]
assert max(t)<1640995200 and len(t)==1826
C=Counter();seen=set();prev=-1
for O in t-DAY:
    j=np.searchsorted(T+2*DAY,O,side="right")-1
    assert j>=0 and T[j]+2*DAY<=O
    if (O-T[j])//DAY>7:
        C["not_admitted"]+=1;continue
    C["admitted"]+=1
    if j==prev:C["carry_same_pair"]+=1
    else:
        seen.add(j)
        C["pair_episodes"]+=1
    C["extra_age_pair"]+=int(A[j,0]!=j)
    C["extra_age_seventeen_only"]+=int(A[j,1]!=j)
    C["now_stale_pair"]+=int((O-T[A[j,0]])//DAY>7)
    C["now_stale_seventeen_only"]+=int((O-T[A[j,1]])//DAY>7)
    for k,jj in enumerate(A[j]):assert T[jj]+2*DAY<=O
    prev=j
assert len(seen)==C["pair_episodes"]
real=Counter(F[j] for j in seen)
print(json.dumps(dict(n=len(t),pair_dates=len(seen),patterns={
  "same_both":real[(False,False)],"new_9_only":real[(True,False)],"new_17_only":real[(False,True)],"new_both":real[(True,True)]
},origins=C),indent=2))
