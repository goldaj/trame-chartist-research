"""Audit resolution sensitivity of H1-1029 without refitting."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.dominance_h1_1029 import boundaries,W

def audit():
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.hourly(root,54); ht,h=read("H1",f,tr.H1)
    g=dt["t"][:,None]-3*tr.H1-tr.H1*np.arange(W-1,-1,-1)
    j=np.minimum(np.searchsorted(ht,g),len(ht)-1);hh=h[j]
    assert len(g)==43800 and g.max()<tr.END and (ht[j]==g).all()
    b=np.log(hh[:,:,3]/hh[:,:,0])
    x=np.where(np.abs(b)>.001,b,0)
    c,order=boundaries(x)
    assert (c>0).sum()==20215
    results={}
    def stat(a,b):
        return dict(n=int((b>0).sum()),moved=int(((a!=b)&(a>0)&(b>0)).sum()),
             lost=int(((a>0)&(b==0)).sum()),new=int(((a==0)&(b>0)).sum()))
    for bp in (1,2.5,5):
        h=bp*1e-4
        q=np.rint(x/h)*h
        fixed,unchanged=boundaries(q)
        np.testing.assert_equal(unchanged,order)
        quantized=np.rint(b/h)*h
        that=boundaries(np.where(np.abs(quantized)>.001,quantized,0))[0]
        results[str(bp)]={"fixed_alphabet":stat(c,fixed),"requantize_before_letters":stat(c,that)}
    return dict(n=len(c),base=int((c>0).sum()),arms=results)

if __name__=="__main__":print(json.dumps(audit(),sort_keys=True,indent=2))
