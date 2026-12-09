"""D1-788: a ratio excursion returns while its stablecoin-denominated proxy stays inside."""
from hashlib import sha256
import json
from pathlib import Path
import sys
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref, triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
PROTOCOL="2bf8b285a1fd986abc23776db1e4b1daf9073bd8"


def glyph(x,witness,mode="full"):
    n,w=x.shape
    xl,xh=x[:,:4].min(1),x[:,:4].max(1)
    wl,wh=witness[:,:4].min(1),witness[:,:4].max(1)
    z=np.zeros((n,5));start=np.full(n,-1);old=np.zeros(n);peak=np.zeros(n)
    for k in range(4,w):
        below=x[:,k]<xl-1e-12;above=x[:,k]>xh+1e-12
        pos=above.astype(int)-below.astype(int)
        allow=(xh-xl)>1e-12
        if mode!="no_veto":allow&=(witness[:,k]>=wl-1e-12)&(witness[:,k]<=wh+1e-12)
        hit=(start>=0)&(pos==0)&allow&(z[:,0]==0)
        z[hit]=np.c_[np.ones(n),np.full(n,(k-3)/8),old,(k-start)/8,np.tanh(peak)][hit]
        start[~allow|(pos==0)]=-1
        new=allow&(pos!=0)&((start<0)|(pos!=old))
        peak[new]=0;old[new]=pos[new];start[new]=k
        excess=np.maximum(x[:,k]-xh,xl-x[:,k])
        peak=np.where(start>=0,np.maximum(peak,excess/np.maximum(xh-xl,1e-12)),0.)
    return z


def check():
    x=np.array([[0,1,0,1,1.2,.9,1.5]])
    b=np.full_like(x,.5);b[0,:4]=[0,1,0,1]
    z=glyph(x,b)
    assert z[0,1]==2/8 and z[0,2]==1
    np.testing.assert_array_equal(z,glyph(x[:,:6],b[:,:6]))
    b[0,5]=1.01
    assert not glyph(x,b).any() and glyph(x,b,"no_veto")[0,0]==1
    x[0,5]=-.1;x[0,6]=.9;b[0,5]=.5
    assert glyph(x,b)[0,2]==-1


def run(out):
    check();root=Path(".")
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    grid=t[:,None]-2*tr.DAY-(6*tr.H1)*np.arange(11,-1,-1)
    bt,bp,gt,gp,src=ref.build(root)
    b,bo,_=ref.on_grid(grid,bt,bp,0);g,go,_=ref.on_grid(grid,gt,gp,0)
    old,oo,_=ref.on_grid(grid-7*tr.DAY,gt,gp,0)
    ok=(bo&go&oo).all(1);ratio=b-g
    assert grid[ok].min()>=int(np.datetime64("2020-09-01","s").astype(int))
    data=dict(cross=glyph(ratio,b),usd=glyph(b,ratio),no_veto=glyph(ratio,b,"no_veto"),
              lag=glyph(b-old,b))
    cut=int(np.datetime64("2021-01-01","s").astype(int))
    train=ok&(t<cut-20*tr.DAY);mon=ok&(t>=cut)
    pred={"base":q.copy()};counts={};fits={}
    for name,x in data.items():
        closed=x[:,0]>0
        a=train&closed;ev=mon&closed
        counts[name]=[int(a.sum()),int(ev.sum())]
        use=a.sum()>=20 and mon.sum()>=180 and ev.any()
        fits[name]=bool(use)
        pred[name]=q.copy()
        if use:pred[name][ev]=np.clip(q[ev]+.5*fit(x,y,a,np.flatnonzero(ev)),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,n_train=int(train.sum()),n_monitor=int(mon.sum()),
      counts=counts,fits=fits,**src)
    if mon.any():result["matched"]=summary(t[mon],y[mon],p[mon],{k:v[mon] for k,v in pred.items()})
    result["pooled"]=summary(t,y,p,pred)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=mon,**pred)


if __name__=="__main__":
    run(Path(sys.argv[1]))
