"""H1-672: compress syntax through the next disjoint block."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="a08196c58526d65fd17067e3b7639b60c4b502b7"
BASE=3**np.arange(3,-1,-1);IDS=np.arange(81);INDEX=np.eye(81)
def words(x):
    return np.sign(np.round(x[:,:,3]-x[:,:,0],12).reshape(-1,4,4).sum(2)).astype(int)
def vocab(ix,y):
    n=np.bincount(ix,minlength=81);s=np.bincount(ix,weights=y-1,minlength=81)
    z=(s+10*(y.mean()-1))/(n+10)
    cl=np.empty(81,int);cl[np.lexsort((IDS,z))]=IDS//9
    return cl
def nextprob(ids,y,te,k):
    b=np.bincount(3*ids+y,minlength=3*k).reshape(k,3)+1
    return (b/b.sum(1,keepdims=True))[te]
def check():
    ix=np.repeat([0,72],12);labels=np.repeat([0,2],12)
    z=vocab(ix,labels);assert z[0]==0 and z[72]==8
    np.testing.assert_equal(np.bincount(z),np.full(9,9))
    np.testing.assert_allclose(nextprob(np.array([0]),np.array([2]),[0,1],9).sum(1),1)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(words(f),words(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);letters=words(x);ix=(letters+1)@BASE
    mature=t+2*tr.H1;raw,admiss=source(ht,hx,mature);admiss&=ok&(mature<tr.END)
    aux=words(raw)[:,-1]+1
    maps=dict(cross=9,shift=9,suffix=9,exact=81)
    pred={k:q.copy() for k in ("base","last",*maps)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    losses={k:0. for k in maps};hits={k:0 for k in maps};naux=0;changed=0
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        boundary=start-20*tr.H1
        train=ok&(t<boundary);ev=ok&(mo==month);at=admiss&(mature<boundary)
        if at.sum()<720 or not ev.any():continue
        assert np.all(mature[at]<boundary)
        adj|=ev;ae=ev&admiss;naux+=ae.sum()
        v=dict(cross=vocab(ix[at],aux[at]),shift=vocab(ix[at],np.roll(aux[at],37)),
               suffix=IDS%9,exact=IDS)
        changed+=int((v["cross"][ix[ev]]!=v["shift"][ix[ev]]).sum())
        take=train|ev
        for kn,cls in v.items():
            n=maps[kn];typ=cls[ix];f=np.zeros((len(t),n))
            f[take]=INDEX[typ[take],:n]
            pred[kn][ev]=tr.fit(f,q,y,train,ev)
            g=nextprob(typ[at],aux[at],typ[ae],n)
            losses[kn]-=float(np.log2(g[np.arange(ae.sum()),aux[ae]]).sum())
            hits[kn]+=int((g.argmax(1)==aux[ae]).sum())
        pred["last"][ev]=tr.fit(letters[:,-1:],q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      aux_n=int(naux),aux_bits={k:v/int(naux) for k,v in losses.items()},aux_hits=hits,
      type_changes_vs_shift=changed,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
