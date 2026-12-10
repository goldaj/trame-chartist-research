"""Audit whether polygon and triangle cut at the same hour on D1-867."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.hullgate_d1_867 import score,make

def poly_times(x):
    first=np.zeros(len(x),int)
    for k in range(3,x.shape[1]+1):
        a,b=x[:,:k,0],x[:,:k,1]
        z=a[:,:,None]*b[:,None,:]-a[:,None,:]*b[:,:,None]
        dir=(a!=0)|(b!=0)
        wall=((z>=0).all(2)|(z<=0).all(2))&dir
        ok=dir.any(1)&~wall.any(1)
        first[(first==0)&ok]=k
    return first

def windows(t,p,end):
    ds=t[t%tr.DAY==0]
    ii=np.minimum(np.searchsorted(t,ds[:,None]+3600*np.arange(24)),len(t)-1)
    ix=np.minimum(np.searchsorted(ds,end[:,None]-tr.DAY*np.arange(8,0,-1)),len(ds)-1)
    o=p[ii[:,0],0][ix];c=p[ii[:,-1],3][ix]
    hi=p[ii,1].max(1)[ix];lo=p[ii,2].min(1)[ix]
    ln=lambda z:np.log(np.where(np.isfinite(z)&(z>0),z,1.))
    o,c,hi,lo=map(ln,(o,c,hi,lo))
    return np.stack([c-o,hi-np.maximum(o,c)-np.minimum(o,c)+lo],2)

def run():
    x=np.array([[[0,-1],[-1,0],[0,1],[1,0]],[[1,1],[1,2],[2,2],[2,3]]])
    assert poly_times(x).tolist()==[4,0] and not score(x)[0].any()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t=dt["t"];assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);end=t-2*tr.DAY
    ref,ok=make(ht,hx,end);u=windows(ht,hx,end)[ok];assert ok.all()
    out={}
    for bp in (1,5,10):
        w=np.rint(u*10000/bp).astype(np.int64).cumsum(1)
        a,b,_=score(w);p=poly_times(w)
        if bp==1:assert np.array_equal(a/8,ref["hull"][ok,0])
        assert (p[a>0]>0).all() and (p[a>0]<=a[a>0]).all()
        identity=int((a==p).sum());support=int(((a==0)&(p>0)).sum())
        earlier=int(((p>0)&(a>0)&(p<a)).sum())
        out[bp]=dict(triangle=int((a>0).sum()),polygon=int((p>0).sum()),box=int((b>0).sum()),
            identity=identity,added=support,earlier=earlier)
    print(json.dumps(dict(n=len(u),source_sha256=tr.SOURCE,scores=out),sort_keys=True,indent=2))
if __name__=="__main__":run()
