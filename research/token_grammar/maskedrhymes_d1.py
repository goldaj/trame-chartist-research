"""D1-546: align rhymes in two vertical price alphabets."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="fbe68a74c2ce96d81bc73d3ee6a9c97c15ebfcbf"
def grammar(s,w):
    m=[s,w];a=[];b=[]
    for lag in (1,2):
        ss=s[:,:-lag]*s[:,lag:];ww=w[:,:-lag]*w[:,lag:]
        t=ss>0;u=ss<0;v=ww>0;k=np.roll(v,1,1)
        m.extend([t.mean(1),v.mean(1)])
        def link(r):return np.c_[(t&r).mean(1),(t&~r).mean(1),(u&r).mean(1)]
        a.append(link(v));b.append(link(k))
    m,a,b=np.column_stack(m),np.column_stack(a),np.column_stack(b)
    for z in (a,b):
        np.testing.assert_allclose(z[:,0]+z[:,1],m[:,-4])
        np.testing.assert_allclose(z[:,3]+z[:,4],m[:,-2])
    return m,a,b
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    o=op[:,::4];c=cl[:,3::4]
    h=hi.reshape(-1,4,4).max(2);l=lo.reshape(-1,4,4).min(2)
    s=np.sign(np.round(c-o,12))
    w=np.sign(np.round((h-np.maximum(o,c))-(np.minimum(o,c)-l),12))
    return grammar(s,w)
def check():
    s=np.array([[1,1,-1,1]])
    w=np.array([[1,1,-1,1]])
    m,x,z=grammar(s,w);assert x[0,0]!=z[0,0]
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift=encode(x)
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
      origins_with_any_relation=int((seq[adj]!=0).any(1).sum()),different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
