"""D1-888: isolate gold shape from end movement at the daily horizon."""
import json
import sys
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref, triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
from research.token_grammar.harmonic_d1_887 import clocks,check
from research.trame_parallel.world_gold_path import decompose
from research.trame_parallel.valid_midnight_marker import check_midnight


PROTOCOL="D1-888-preregistered"

def word(z):
    u=np.round(np.diff(z,axis=1),12);s=np.sign(u).astype(int);w=24
    f,(d,m,p,a)=clocks(s)
    h=f["front"].any(1);j=f["front"].argmax(1);i=np.arange(len(z))
    marks=np.c_[(j+1)/w,s[i,j],a[i,j]/w,np.tanh(np.cumsum(u,axis=1)[i,j]/.05)]
    return np.c_[np.ones(len(z)),np.tanh(u.sum(1)/.1),np.tanh(abs(u).sum(1)/.1),
                 d[:,-1]/w,m[:,-1]/w**2,p[:,-1]/w,a[:,-1]/w,marks*h[:,None]]

def run(out):
    check();check_midnight(1577836800)
    root=Path(".")
    assert sha256(tr.files(root/"input","H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38)
    t,y,p,q=[dt[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<tr.END
    bt,bp,gt,gp,pins=ref.build(root)
    grid=t[:,None]-2*tr.DAY-tr.H1*np.arange(24,-1,-1)
    usd,bok,_=ref.on_grid(grid,bt,bp,0)
    g,gok,_=ref.on_grid(grid,gt,gp,0)
    good=(bok&gok).all(1)
    stamp=int(np.datetime64("2021-01-01","s").astype(int))
    train=good&(t<stamp-20*tr.DAY);ev=good&(t>=stamp)
    assert train.sum()>=90 and ev.sum()>=180 and t[train].max()<grid[ev,-1].min()
    line,flip,shape=decompose(g)
    sign=lambda x:np.sign(np.round(x[:,-1]-x[:,0],12))
    np.testing.assert_array_equal(sign((usd-g)[good]),sign((usd-line)[good]))
    np.testing.assert_array_equal(sign((usd-g)[good]),sign((usd-flip)[good]))
    np.testing.assert_array_equal(sign((usd-shape)[good]),sign(usd[good]))
    x=word(usd);aa=word(usd-g);only=aa.copy();only[:,-4:]=0
    mats=dict(cross=aa,usd=x,line=word(usd-line),flip=word(usd-flip),
              shape=word(usd-shape),simple=only)
    pp={"base":q[ev].copy()}
    for k,m in mats.items():
        pp[k]=np.clip(q[ev]+.5*fit(m,y,train,np.flatnonzero(ev)),0,1)
    metrics=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 source=tr.SOURCE,training=int(train.sum()),used=int(ev.sum()),reference_sha256=base,
                 matched=summary(t[ev],y[ev],p[ev],pp),
                 closures={k:int((m[ev,-4]>0).sum()) for k,m in mats.items()},**pins)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t[ev],y=y[ev],prior=p[ev],**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
