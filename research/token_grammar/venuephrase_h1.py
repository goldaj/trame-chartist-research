"""H1-530: temporal clauses of cross-venue directional disagreement."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_full import MONTHS,load_month
PROTOCOL="d298a0f23dc99c6ac2d505a0f00cd48d45f460bd"
def glyph(a,b):
    x=a.reshape(-1,2,8);y=b.reshape(-1,2,8)
    d=x*y<0;open_=d.any(2);j=d.argmax(2);i,k=np.indices(j.shape)
    jb=np.minimum(j+1,7);bx=y[i,k,j]*open_
    common=(x[i,k,jb]==y[i,k,jb])&(y[i,k,jb]!=0)&open_&(j<7)
    win=common&(y[i,k,jb]==bx);loss=common&(y[i,k,jb]==-bx)
    return np.c_[open_.mean(1),win.mean(1),loss.mean(1),((j+1)*open_/8).mean(1),bx.mean(1)]
def check():
    x=np.ones((1,16));y=x.copy();y[0,7]=-1
    assert glyph(x,y)[0,0]==.5 and glyph(x,y)[0,1:3].sum()==0
    z=np.roll(y,1,axis=1);assert z.mean()==y.mean() and glyph(x,z)[0,2]==.5
    t=np.arange(80)*tr.H1;q=np.exp(np.arange(80)/1000);o=t[[55]]
    x,a=tr.take(t,q,o-tr.H1,tr.H1,16);q[55:]*=9;y,b=tr.take(t,q,o-tr.H1,tr.H1,16)
    assert a.all() and b.all();np.testing.assert_equal(x,y)
    j=t!=t[53];assert not tr.take(t[j],q[j],o-tr.H1,tr.H1,16)[1].any()
def signs(t,c,end):
    v,ok=tr.take(t,c,end,tr.H1,16)
    return np.sign(v),ok
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    o=t-2*tr.H1;u,ok=signs(ht,hx[:,3],o)
    pool={};pins={}
    for month in MONTHS:
        info,v=load_month(Path("crossvenue02"),month,False);assert not pool.keys()&v.keys()
        pool.update(v);pins[month]=info
    bt,bc=map(np.asarray,zip(*sorted(pool.items())))
    v,b=signs(bt,bc,o);w,g=signs(bt,bc,o-tr.H1);ok&=b&g
    m=np.c_[u.reshape(-1,2,8).mean(2),v.reshape(-1,2,8).mean(2)]
    z=glyph(u,v);r=glyph(u,np.roll(v.reshape(-1,2,8),3,axis=2).reshape(-1,16));s=glyph(u,w)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,r],lag=np.c_[m,s],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_sources=pins,
      mean_fields={k:f[adj].mean(0).tolist() for k,f in (("current",z),("rotate",r),("lag",s))},
      clauses_differ_vs_rotate=int(np.any(z[adj]!=r[adj],axis=1).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
