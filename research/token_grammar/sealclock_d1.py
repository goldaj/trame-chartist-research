"""D1-534: irreversible majority seal before clause end."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="f2b9604e6374aea7e59868dfd1ff1e8101a47d4f"
def encode(b):
    v=np.sign(np.round(b,12)).reshape(-1,4,4)
    cum=v.cumsum(2)
    assured=np.abs(cum)>np.arange(3,-1,-1)
    first=np.argmax(assured,2)
    first=np.where(assured.any(2),first,3)
    total=cum[:,:,-1]
    sealed_sign=np.sign(np.take_along_axis(cum,first[:,:,None],2)[:,:,0])
    np.testing.assert_equal(sealed_sign,np.sign(total))
    early=first<3
    def sync(f): return np.sign(total)*(3-f)/3
    m=np.c_[total/4,early.mean(1)]
    return m,sync(first),sync(np.roll(first,1,1)),early
def check():
    x=np.array([[1,1,1,-1,-1,-1,1,-1]+[0]*8,[1,1,-1,1,-1,-1,-1,1]+[0]*8])
    m,z,w,r=encode(x)
    np.testing.assert_equal(m[0],m[1]);assert z[0,0]>z[1,0] and z[1,1]<z[0,1]
    # The final vote cannot modify the sealed event or its sign.
    y=np.tile(x[0],(3,1));y[:,3]=[-1,0,1]
    mm,zz,ww,rr=encode(y)
    assert (zz[:,0]==z[0,0]).all() and rr[:,0].all()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f[:,:,3]-f[:,:,0]),encode(g[:,:,3]-g[:,:,0])):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,r=encode(x[:,:,3]-x[:,:,0])
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m)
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
      at_least_one_early_seal=int(r[adj].any(1).sum()),early_clauses=int(r[adj].sum()),different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
