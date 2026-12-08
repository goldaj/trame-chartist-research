"""H1-540: signed re-entry after rest intervals."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="0085cd9c08c3d1df13f74246c6d4d477422a4cf5"
def glyph(s,rest):
    count=np.zeros(len(s));y=np.zeros((len(s),3))
    for j in range(8):
        r=rest[:,j];resume=~r&(count>0);k=s[:,j]*resume
        y[:,0]+=resume;y[:,1]+=k*count/8;y[:,2]+=k
        count=np.where(r,count+1,0)
    return np.c_[y/8,count/8]
def encode(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0)
    d=np.round(hi-lo,12);s=np.sign(np.round(cl[:,8:]-op[:,8:],12))
    r=d[:,8:]<=.5*np.median(d[:,:8],axis=1)[:,None]
    m=np.c_[r.mean(1),s.mean(1),(s*~r).mean(1)]
    z=glyph(s,r);w=glyph(s,np.roll(r,3,axis=1))
    return m,z,w,r
def check():
    s=np.array([[1,-1,1,-1,1,-1,1,-1]])
    r=np.array([[1,1,0,0,0,0,0,1]],bool)
    z=glyph(s,r)
    np.testing.assert_equal(z,[[1/8,2/64,1/8,1/8]])
    assert not np.array_equal(z,glyph(s,np.roll(r,1,axis=1)))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=9;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m,z,w,f=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],no_weight=np.c_[m,z[:,[0,2,3]]],margins=m)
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
      differing_from_rotation=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      mean_rest=float(f[adj].mean()),terminal_rest=int((z[adj,3]>0).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
