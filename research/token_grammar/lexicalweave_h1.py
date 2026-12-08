from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.ethpunct_d1 import gather
from research.token_grammar import lexicalgaps_h1 as l,tresillopivot_h1 as r, frictionlexeme_h1 as f,tracenormal_h1 as n
PROTOCOL="d01bcc99a1ab66ae779b0a81f341a7b2fe09871b"
def prod(a,b,c,d):
    return np.c_[a*b,a*c,a*d,b*c,b*d,c*d]
def encode(a):
    x=np.log(a[:,:,:4])
    l0,l1,l2=l.encode(x)
    r0,r1,r2,_=r.encode(x)
    f0,f1,f2=f.encode(a)
    n0,n1,n2,_=n.encode(x)
    local=np.c_[l0,l1]
    aa=np.c_[local,r0,r1,f0,f1,n0,n1]
    assert aa.shape[1]==34
    flow=prod(l1[:,0]-l1[:,3],r1[:,1],f1[:,2],n1[:,0])
    alt=prod(l2[:,0]-l2[:,3],r2[:,1],f2[:,2],n2[:,0])
    return local,aa,flow,alt
def check():
    for m in (l,r,f,n):m.check()
    v=np.ones(1)
    np.testing.assert_equal(prod(v,v,v,v),np.ones((1,6)))
    assert not np.array_equal(prod(v,v,-v,v),prod(v,v,v,v))
    step=tr.H1;t=np.arange(80)*step
    a=np.tile([10.,14.,8.,12.,1.],(80,1))
    u,g=gather(t,a,t[[55]]-2*step,16)
    a[54,3]=8;y,b=gather(t,a,t[[55]]-2*step,16)
    assert g.all() and b.all();np.testing.assert_equal(encode(u),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=gather(ht,hx,end,16);m,q0,z,w=encode(a)
    obs=dict(cross=np.c_[q0,z],rotate=np.c_[q0,w],margins=q0,lexical=m)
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
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      active_products=(z[adj]!=0).sum(0).tolist(),last_train_rank_additive=int(np.linalg.matrix_rank(q0[train]-q0[train].mean(0))),last_train_rank_cross=int(np.linalg.matrix_rank(obs["cross"][train]-obs["cross"][train].mean(0))),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
