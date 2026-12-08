"""H1-538: causal parent role under a two-threshold type."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="10d51b0e293ac43e3b1dd4e2a6351c594b7d5c7b"
def glyph(s,strong,local=False):
    inherit=np.zeros(len(s));laststrong=inherit.copy();out=np.zeros((len(s),4))
    for j in range(8):
        x=s[:,j];f=strong[:,j];same=x*inherit
        out[:,0]+=x*(~f&(same>0));out[:,1]+=x*(~f&(same<0));out[:,2]+=~f&(inherit!=0)
        out[:,3]+=f&(x*laststrong<0)
        laststrong=np.where(f,x,laststrong)
        inherit=np.where(f,x,0 if local else inherit)
    return out/8
def encode(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0);d=hi-lo;b=np.round(cl-op,12)
    l=np.median(abs(b[:,:8]),axis=1);r=np.median(d[:,:8],axis=1)
    f=(abs(b[:,8:])>l[:,None])&(d[:,8:]>r[:,None]);s=np.sign(b[:,8:])
    m=np.c_[(s*f).mean(1),(s*~f).mean(1),f.mean(1)]
    return m,glyph(s,f),glyph(s,np.roll(f,3,axis=1)),glyph(s,f,True),f
def check():
    s=np.array([[1,1,-1,1,1,-1,1,-1.]])
    f=np.array([[1,0,0,0,0,0,0,0]],bool)
    g=glyph(s,f);assert g[0,2]==7/8 and glyph(s,f,True)[0,2]==1/8
    q=np.roll(f,3,axis=1);assert q.mean()==f.mean() and (glyph(s,q)!=g).any()
    assert not glyph(s,np.zeros_like(f)).any()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=9;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m,z,w,l,f=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],local=np.c_[m,l],margins=m)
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
      differing_from_local=int(np.any(z[adj]!=l[adj],axis=1).sum()),
      mean_strong=float(f[adj].mean()),mean_inherited=float(z[adj,2].mean()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
