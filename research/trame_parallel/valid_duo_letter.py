"""Audit next active symbols on identical prediction origins."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.duodensity_d1_931 import words,T,ALT,cuts

def probe(a,M):
    h=cuts(a,M)[:,0]
    state=np.full(len(a),4095,int)
    out=np.zeros(len(a),int)
    for k,j in enumerate(a.T,1):
        m=j!=0
        state[m]=M[state[m],(j[m]+1)//2]
        s=h==k
        assert np.all((M[state[s],0]!=0)^(M[state[s],1]!=0))
        out[s]=np.where(M[state[s],1]!=0,1,-1)
    return h,out

def audit():
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.daily_record(root,38)
    ht,h=read("H1",f,tr.H1)
    a,ok=words(ht,h,dt["t"]-2*tr.DAY)
    assert len(a)==1826 and ok.all() and dt["t"].max()<tr.END
    j,p=probe(a,T);k,q=probe(a,ALT)
    assert (j>0).sum()==826 and (k>0).sum()==1624
    idx=np.arange(len(a))
    def after(e):
        mat=(np.arange(a.shape[1])+1>e[:,None])&(a!=0)
        return a[idx,mat.argmax(axis=1)]*mat.any(axis=1)
    def stat(e,x,filter):
        m=(e>0)&filter
        y=after(e)
        z=m&(y!=0)
        last=a[idx,np.maximum(e-1,0)]
        return dict(closed=int(m.sum()),observable=int(z.sum()),correct=int((z&(x==y)).sum()),
                    persist=int((z&(last==y)).sum()),reverse=int((z&(-last==y)).sum()),
                    agree_persistence=int((m&(last==x)).sum()))
    equal=(j>0)&(j==k)
    return dict(n=len(a),ordinary=stat(j,p,ok),alternating=stat(k,q,ok),
         equal_ordinary=stat(j,p,equal),equal_alternating=stat(k,q,equal),equal_conflict=int((equal&(p!=q)).sum()))
if __name__=="__main__":print(json.dumps(audit(),sort_keys=True,indent=2))
