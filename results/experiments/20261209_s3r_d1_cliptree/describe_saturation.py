from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.reciprocalecho_d1_749 import fields
p=Path(".");f=p/"input"
dt,_=tr.daily_record(p,38)
t=dt["t"];mt,mx=read("M1",f,60);e=t-2*tr.DAY
def probe(a):
    n=len(a); L=np.zeros(n); clips=np.zeros(n,bool); difference=np.zeros(n,bool)
    for k in range(16):
        s=L+a[:,k];clips|=abs(s)>1;L=np.clip(s,-1,1)
        if k+1 not in (4,8,16):continue
        ar=a[:,:k+1]
        while ar.shape[1]>1:
            t=ar[:,::2]+ar[:,1::2]
            clips|=(abs(t)>1).any(1)
            ar=np.clip(t,-1,1)
        difference|=np.round(ar[:,0]-L,12)!=0.
    return dict(n=n,median_abs=float(np.median(abs(a[:,:16]))),saturation=int(clips.sum()),unequal_values=int(difference.sum()))
for step in (1,5):
 a,_,v=fields(mt,mx,e,step)
 print(step,probe(a[v]))
