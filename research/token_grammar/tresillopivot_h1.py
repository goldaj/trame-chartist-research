from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="f252012da73c1c18a15fcca29fe4e16b477a7417"
def motif(v,j,steps):
    x=np.take_along_axis(v,(j[:,None]+np.array(steps))%8,1)
    d=np.maximum(abs(v).sum(1),1e-14)
    return np.c_[abs(x).sum(1)/d,x.sum(1)/d,np.sign(x).mean(1)]
def encode(a):
    b=np.round(a[:,:,3]-a[:,:,0],12)
    u,v=b[:,:8],b[:,8:]
    j=abs(u).argmax(1)
    f=np.c_[j/8,np.sin(np.pi*j/4),np.cos(np.pi*j/4)]
    m=np.c_[np.sign(u).mean(1),np.sign(v).mean(1),u.sum(1)/np.maximum(abs(u).sum(1),1e-14),v.sum(1)/np.maximum(abs(v).sum(1),1e-14),f[:,1:]]
    return m,motif(v,j,[0,3,6]),motif(v,j,[0,2,5]),motif(v,np.zeros_like(j),[0,3,6])
def fixture():
    x=np.array([[0,3,0,0,3,0,0,3]])
    j=np.array([1])
    assert motif(x,j,[0,3,6])[0,0]==1 and motif(x,j,[0,2,5])[0,0]==1/3
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w,f=encode(a)
    obs=dict(cross=np.c_[m,z],reverse=np.c_[m,w],fixed=np.c_[m,f],margins=m)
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
      differing_word_vs_reverse=int((z[adj]!=w[adj]).any(1).sum()),
      nontrivial_phase=int((f[adj]!=z[adj]).any(1).sum()),
      decisions_vs_reverse=int(((pred["cross"]>p)!=(pred["reverse"]>p)).sum()),decisions_vs_fixed=int(((pred["cross"]>p)!=(pred["fixed"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
