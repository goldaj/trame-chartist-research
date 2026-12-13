from collections import defaultdict
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickveto_d1 import gather
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"

def sig(x,b):
    return x[-1]-x[0],tuple(sorted((j-i)//b for i,j in combinations(x,2)))
def tri(x):
    return sum(sorted((b-a,c-b))==[1,3] for a,b,c in combinations(x,3))
A=(0,1,4,10,12,17);B=(0,1,8,11,13,17)
assert sig(A,1)==sig(B,1) and tri(A)!=tri(B)
sigs={b:defaultdict(set) for b in (1,2)}
for w in combinations(range(1,18),5):
    x=(0,*w);v=tri(x)
    for b in sigs:sigs[b][sig(x,b)].add(v)
def catalog(u):
    r=np.round(np.abs(np.log(u[:,3]/u[:,0])),14)
    if (r>0).sum()<6:return None
    return tuple(sorted(np.argsort(-r,kind="stable")[:6].tolist()))
assert catalog(np.ones((18,5))) is None
probe=np.tile([1.,2.,.5,1.1,4.],(18,1))
probe[:,3]=np.linspace(1.,2.,18)
assert catalog(probe)==catalog(probe*23.)
d=Path("daily39/private_predictions.npz")
assert sha256(d.read_bytes()).hexdigest()==REF
z=np.load(d); t=z["t"]
assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
ht,h=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,h=ht[:i],h[:i]
assert sha256(ht.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==PIN
u,ok=gather(ht,h,t-tr.DAY-tr.H1)
pats=[catalog(v[-18:]) if keep else None for v,keep in zip(u,ok)]
from collections import Counter
years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
counts=defaultdict(Counter)
for y in range(2017,2022):
    rows=[(sig(x,2),tri(x)>0) for i,x in enumerate(pats)
          if x is not None and years[i]==y and len({v>0 for v in sigs[2][sig(x,2)]})>1]
    diagnostic=[k for k,v in rows if min(counts[k][True],counts[k][False])>=1]
    admissible=[k for k,v in rows if min(counts[k][True],counts[k][False])>=4]
    print(y,len(rows),len(set(k for k,v in rows)),len(diagnostic),len(admissible),len(set(admissible)))
    for k,v in rows:counts[k][v]+=1
print("classes_seen_both",sum(min(v[True],v[False])>=1 for v in counts.values()))
