"""Separate within-word from between-word opening seams."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="709daf439a4f7569ab1b9babf17cde49c23a4336"
def pack(b,g,ii=(3,7,11)):
    den=np.maximum(abs(b).sum(1)+abs(g).sum(1),1e-14)
    z=g[:,ii];ext=np.c_[z.sum(1),abs(z).sum(1)]/den[:,None]
    total=np.c_[g.sum(1),abs(g).sum(1)]/den[:,None]
    return np.c_[b.sum(1)/den,b[:,-1]/den,total],np.c_[total-ext,ext]
def check():
    b=np.ones((1,16));g=np.zeros((1,15));g[0,3]=2
    m,x=pack(b,g);n,y=pack(b,np.roll(g,1,axis=1))
    np.testing.assert_equal(m,n);assert x[0,2]>0 and y[0,2]==0
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f,a=source(t,x,o);x[56:,:4]*=10
    g,b=source(t,x,o);assert a.all() and b.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    op,hi,lo,cl=np.moveaxis(a,-1,0);b=cl-op;g=op[:,1:]-cl[:,:-1]
    np.testing.assert_allclose(b.sum(1)+g.sum(1),cl[:,-1]-op[:,0],atol=1e-12)
    m,x=pack(b,g);_,f=pack(b,g,(4,8,12))
    np.testing.assert_allclose(x[:,:2]+x[:,2:],m[:,2:],atol=1e-14)
    obs=dict(cross=np.c_[m,x],shifted=np.c_[m,f],outside=np.c_[m,x[:,2:]],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      gap_mass_mean_pct=float(100*m[adj,3].mean()),outside_mass_mean_pct=float(100*x[adj,3].mean()),
      window_diff_vs_shift_pct=float(100*np.any(abs(x[adj]-f[adj])>1e-10,axis=1).mean()),
      outside_vs_full_max_probability_diff=float(abs(pred["cross"]-pred["outside"]).max()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
