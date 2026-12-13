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
z=np.load(d); t,y,p,q=[z[k] for k in ("t","y","prior","additive")]
assert len(t)==1826 and t.max()<tr.END and np.all(t%tr.DAY==0)
ht,h=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,h=ht[:i],h[:i]
assert sha256(ht.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==PIN
u,ok=gather(ht,h,t-tr.DAY-tr.H1)
pats=[catalog(v[-18:]) if keep else None for v,keep in zip(u,ok)]
y=y.astype(bool); good=(q>p)==y
w=np.where(y,.5/y.sum(),.5/(~y).sum())
print(len(t),sum(v is not None for v in pats),sum(w[good]))
for b,g in sigs.items():
    use=np.array([v is not None and len(g[sig(v,b)])>1 for v in pats])
    print(b,len(g),sum(len(s)>1 for s in g.values()),int(use.sum()),
          round(w[use].sum(),8),int((use&~good).sum()),
          round(w[good|use].sum(),8))
