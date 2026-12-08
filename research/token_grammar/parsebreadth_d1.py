from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="a1ca905f4171a68605ab747b5e4142d1e80040a3"
from itertools import product
CUTS=np.array([(0,a,a+b,a+b+c,16) for a,b,c,d in product(range(2,7),repeat=4) if a+b+c+d==16])
def glyph(x,cuts=CUTS):
    p=np.c_[np.zeros(len(x)),np.cumsum(x,axis=1)]
    s=np.sign(np.diff(p[:,cuts],axis=2))
    ok=(s[:,:,:-1]*s[:,:,1:]<0).all(2)
    n=ok.sum(1);n0=np.maximum(n,1)
    b=cuts[:,2];u=(ok*b).sum(1)/n0
    d=np.sqrt((ok*(b-u[:,None])**2).sum(1)/n0)
    return np.c_[n/len(cuts),(ok*s[:,:,0]).sum(1)/n0,d/16]
def encode(a):
    s=np.sign(np.round(a[:,:,3]-a[:,:,0],12))
    m=np.c_[s.mean(1),(s!=0).mean(1),(s[:,:-1]*s[:,1:]<0).mean(1),s[:,-1]]
    return m,glyph(s),glyph(np.roll(s,3,axis=1)),glyph(s,np.array([[0,4,8,12,16]]))
def fixture():
    x=np.array([[1]*4+[-1]*4+[1]*4+[-1]*4])
    y=np.array([[1]*8+[-1]*8])
    assert x.sum()==y.sum() and glyph(x)[0,0]>0 and glyph(y)[0,0]==0
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w,f=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],fixed=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      count_partitions=len(CUTS),admissible_any=int((z[adj,0]>0).sum()),admissible_fixed=int((f[adj,0]>0).sum()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
