"""D1-559: read conflicting OHLC parent and signed child votes."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="a693551bb525bb87681d47ebae0c1aaaaeca2ba9"
def encode(x):
    op=x[:,:,0].reshape(-1,4,4);cl=x[:,:,3].reshape(-1,4,4)
    b=np.round(cl-op,12)
    total=np.round(cl[:,:,-1]-op[:,:,0],12)
    u=np.sign(total); vote=np.sign(np.sign(b).sum(2))
    loc=np.abs(b).argmax(2);dom=np.take_along_axis(b,loc[:,:,None],2).squeeze(2)
    a=np.sign(np.round(total-dom,12));z=np.sign(np.round(total-b[:,:,0],12))
    def marks(v,after,pos):
        dis=u*v<0
        return np.c_[dis.mean(1),(dis*u).mean(1),(dis&(after==v)).mean(1),(dis*pos/3).mean(1)]
    m=np.c_[u,vote,(u!=np.sign(np.round(b.sum(2),12))).mean(1)]
    return m,marks(vote,a,loc),marks(np.roll(vote,1,1),a,loc),marks(vote,z,0),u*vote<0,(u!=np.sign(np.round(b.sum(2),12)))
def check():
    x=np.zeros((1,16,4));b=np.tile([1.,1.,1.,-5.],4)
    x[0,:,0]=np.r_[0,np.cumsum(b)[:-1]];x[0,:,3]=np.cumsum(b)
    _,a,_,f,z,_=encode(x)
    assert a.tolist()==[[1.,-1.,1.,1.]] and f.tolist()==[[1.,-1.,0.,0.]] and z.all()
    b=np.roll(b,1)
    x[0,:,0]=np.r_[0,np.cumsum(b)[:-1]];x[0,:,3]=np.cumsum(b)
    assert encode(x)[1].tolist()==[[1.,-1.,1.,0.]]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,first,opp,gaps=encode(x)
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m,first=np.c_[m,first])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in obs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      groups_with_opposition=int(opp[adj].sum()),
      groups_gap_sign_changed=int(gaps[adj].sum()),
      groups_opposition_and_gap_sign_changed=int((opp[adj]&gaps[adj]).sum()),
      groups_restored_by_removal=int(round((seq[adj,2]*4).sum())),
      decisions_vs_first=int(((pred['cross']>p)!=(pred['first']>p)).sum()),
      different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
