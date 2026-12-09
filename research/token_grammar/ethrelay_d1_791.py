"""D1-791: directional relay between the base and the relative return."""
from hashlib import sha256
import json
from pathlib import Path
import sys
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.triangleecho_h1_864 import tape
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
PROTOCOL="7e02de62fc89445793f9489dd2b70758645f1403"


def glyph(b,r,e,mode):
    net=b+r
    good=(abs(net)>1e-6)&(b*r<0)&(e*net>0)&(abs(net-e)<=.0005)
    btc=abs(b)>abs(r)
    swap=btc[:,:-1]&~btc[:,1:]
    if mode=="reverse":swap=~btc[:,:-1]&btc[:,1:]
    hit=good[:,:-1]&good[:,1:]&swap
    if mode!="loose":hit&=net[:,:-1]*net[:,1:]>0
    i=hit.argmax(1);closed=hit.any(1);j=np.arange(len(b))
    share=abs(r)/np.maximum(abs(r)+abs(b),1e-14)
    err=net-e
    out=np.c_[closed,(i+2)/6,np.sign(net[j,i+1]),share[j,i],share[j,i+1],
              np.tanh(50*(err[j,i]+err[j,i+1]))]
    out[~closed]=0
    return out


def check():
    b=np.array([[.04,-.02,.08]]);r=np.array([[-.01,.035,-.03]]);e=b+r
    z=glyph(b,r,e,"full")
    assert z[0,1]==2/6 and z[0,2]==1
    np.testing.assert_array_equal(z,glyph(b[:,:2],r[:,:2],e[:,:2],"full"))
    e[0,1]=-.01
    assert not glyph(b,r,e,"full").any()


def run(out):
    check();root=Path(".")
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    grid=t[:,None]-2*tr.DAY-(4*tr.H1)*np.arange(6,-1,-1)
    names=("BTCUSDT","ETHBTC","ETHUSDT")
    inputs=[tape(root,s) for s in names]
    def series(v,t):return np.array([[v.get(z,np.nan) for z in row] for row in t])
    base0,relative,direct=[series(v,grid) for v,_,_ in inputs]
    old=series(inputs[1][0],grid-tr.DAY)
    ok=np.isfinite(np.c_[base0,relative,direct,old]).all(1)
    b,r,e,lag=(np.nan_to_num(np.diff(x,axis=1)) for x in (base0,relative,direct,old))
    data=dict(cross=glyph(b,r,e,"full"),reverse=glyph(b,r,e,"reverse"),
        loose=glyph(b,r,e,"loose"),lag=glyph(b,lag,e,"full"))
    src=dict(pins={n:v[1] for n,v in zip(names,inputs)},rejected={n:v[2] for n,v in zip(names,inputs)})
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
