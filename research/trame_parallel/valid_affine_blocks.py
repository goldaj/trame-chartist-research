"""Audit once-published fixed H1-938 forecasts without reading prices or refitting."""
import sys,json
from hashlib import sha256
from pathlib import Path
import numpy as np

def parts(y,h):
    return np.stack((h&y,~h&~y,y,~y),1)

def ba(x):
    return .5*(x[...,0]/x[...,2]+x[...,1]/x[...,3])

def draw(v,w,L,k=4000):
    n=len(v)
    starts=np.random.default_rng(20261210+L).integers(n,size=(k,(n+L-1)//L))
    ix=((starts[:,:,None]+np.arange(L))%n).reshape(k,-1)[:,:n]
    return ba(v[ix].sum(1))-ba(w[ix].sum(1))

def check():
    a=np.array([[i+1,8-i,10,10] for i in range(8)])
    b=a[::-1].copy();b[:,0]+=1
    assert np.array_equal(draw(a,a,3),np.zeros(4000))
    np.testing.assert_array_equal(draw(a,b,3),-draw(b,a,3))
    n=60;L=3;start=59
    assert ((start+np.arange(L))%n).tolist()==[59,0,1]

def main(p):
    check()
    pin=sha256(p.read_bytes()).hexdigest()
    assert pin=="6509d1a91ed4281ce6bfd7e3d3f3e172f338dc0eeffd0d618a5fea04b9652a96"
    with np.load(p,allow_pickle=False) as d:
        t=d["t"].astype("datetime64[s]")
        assert len(t)==43800 and np.all(t[:-1]<t[1:]) and t.min()>=np.datetime64("2017-01-01") and t.max()<np.datetime64("2022-01-01")
        y=d["y"].astype(bool)
        a,b=parts(y,d["cross"]>d["prior"]),parts(y,d["base"]>d["prior"])
    m,ix=np.unique(t.astype("datetime64[M]"),return_inverse=True)
    assert len(m)==60 and np.all(np.diff(m).astype(int)==1)
    a=np.stack([a[ix==i].sum(0) for i in range(len(m))])
    b=np.stack([b[ix==i].sum(0) for i in range(len(m))])
    both=lambda A,B:[float(ba(A)),float(ba(B)),float(ba(A)-ba(B))]
    scores=both(a.sum(0),b.sum(0))
    np.testing.assert_allclose(scores[:2],[.5572588810548869,.5571427244616225],rtol=0,atol=1e-14)
    out={"protocol_sha256":"9959934b04987a44b968101c1ed8c829c23c4f88395360692fe1203b6d891d31",
         "code_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),
         "paired_archive_sha256":pin,"n":len(t),"score_order":["candidate","CUT","difference"],"pooled":scores,"blocks":{},"years":{}}
    for l in (1,3,6,12):
        z=draw(a,b,l)
        out["blocks"][l]=dict(ci95=np.quantile(z,[.025,.975]).tolist(),lower95=float(np.quantile(z,.05)))
    for yr in np.unique(m.astype("datetime64[Y]")):
        hit=m.astype("datetime64[Y]")==yr
        out["years"][str(yr)]=dict(year=both(a[hit].sum(0),b[hit].sum(0)),excluding_year=both(a[~hit].sum(0),b[~hit].sum(0)))
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
    main(Path(sys.argv[1]))
