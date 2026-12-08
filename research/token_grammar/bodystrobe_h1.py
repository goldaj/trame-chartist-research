"""H1-704: one voice determines samples of the other."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="882a90aebd838708321163c7fb4461cdd52da420"
def gate(b):
    pos=0;last=0;pending=False;out=[]
    for x in b:
        out.append(pending);pos+=int(x);v=int(np.sign(pos))
        pending=bool(v and last and v!=last)
        if v:last=v
    return np.array(out,dtype=bool),pending
def desc(w,p):
    z=w[p];n=max(1,len(z))
    return [z.sum()/n,np.count_nonzero(z)/n,z[-1] if len(z) else 0,
            np.sum(z[1:]*z[:-1]<0)/n]
def fields(x):
    b,w=word(x).transpose(1,0,2)
    gp=[gate(u) for u in b]
    masks,wait=zip(*gp);m=np.array(masks);n=m.sum(1)
    c=np.arange(16)[None,:]>=16-n[:,None]
    r=np.roll(m,3,axis=1)
    np.testing.assert_equal(n,r.sum(1));np.testing.assert_equal(n,c.sum(1))
    f=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            w.mean(1),abs(w).mean(1),w[:,-4:].mean(1),abs(w[:,-4:]).mean(1),n/16,wait]
    fs={k:np.c_[f,np.array([desc(u,v) for u,v in zip(w,p)])] for k,p in
        dict(cross=m,rotated=r,recent=c).items()}
    fs["margins"]=f
    return fs
def check():
    z=[1,-1,-1,1,1,-1,-1]
    a,p=gate(z);np.testing.assert_equal(a,[0,0,0,1,0,1,0]);assert p
    for i in range(len(z)+1):np.testing.assert_equal(gate(z[:i])[0],a[:i])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);fs=fields(x)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()), with_reading=int((fs['cross'][adj,8]>0).sum()), waiting=int(fs['cross'][adj,9].sum()),
      feature_rows_changed={k:int(np.any(v[adj,10:]!=fs["cross"][adj,10:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
