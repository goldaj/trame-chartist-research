"""Continuous delayed expert mixing over the unchanged D1-335 archive."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr,grammarrout_d1 as gp
from research.token_grammar.wickchoir import read,summary
PROTOCOL="1752406974a473386a9dab43c5ca1c844b373011"

def states(a):
    return 2*(a[:,-4:].sum(1)>0).astype(int)+(abs(a[:,-4:]).sum(1)>abs(a[:,:4]).sum(1))

def mix(t,y,pool,valid,real,stale,min_global=90,min_local=25):
    n,k=pool.shape
    schemes=("cross","stale","global")
    pred={name:pool[:,0].copy() for name in (*schemes,"uniform")}
    a=np.full((3,4,k),1/k);c=np.zeros((3,4),int)
    group=np.stack([real,stale,np.zeros(n,int)])
    eff=np.zeros((3,n));reported=np.zeros(n,bool);j=0;slots=np.arange(3)
    factor=np.exp(-8*np.square(pool-y[:,None]))
    for i,close in enumerate(t):
        while j<i and t[j]<=close-21*tr.DAY:
            if valid[j]:
                state=group[:,j]
                w=a[slots,state]*factor[j]
                a[slots,state]=.98*w/w.sum(1,keepdims=True)+.02/k
                c[slots,state]+=1
            j+=1
        if not valid[i] or c[2,0]<min_global:continue
        reported[i]=True
        pred["uniform"][i]=pool[i].mean()
        for m,name in enumerate(schemes):
            s=group[m,i]
            if c[m,s]<min_local: continue
            w=a[m,s];pred[name][i]=w@pool[i]
            eff[m,i]=1/(w@w)
    return pred,eff,reported

def check():
    t=np.arange(100)*tr.DAY;y=np.resize([False,True],100);valid=np.ones(len(t),bool)
    p=np.c_[np.full(len(t),.51),np.where(y,.8,.2)]
    g=np.zeros(len(t),int)
    a,eff,ok=mix(t,y,p,valid,g,g,1,1)
    assert a["cross"][20]==.51 and a["cross"][42]!=.51 and ok[21] and not ok[20]
    assert eff[0,50]>0 and np.array_equal(a["cross"],a["global"])
    y[60:]=~y[60:]
    b,_,_=mix(t,y,p,valid,g,g,1,1)
    np.testing.assert_array_equal(a["cross"][:81],b["cross"][:81])
    assert np.any(a["cross"][81:]!=b["cross"][81:])

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    pool,ids,refs,rej=gp.inventory(t,y,p,q)
    assert len(refs)==40 and refs==json.loads(Path("daily335/a/metrics.json").read_text())["accepted_cycles"]
    ht,hx=read("H1",folder,tr.H1);o=t-tr.DAY
    a,aa=tr.take(ht,hx[:,3],o,tr.DAY,8)
    b,bb=tr.take(ht,hx[:,3],o-7*tr.DAY,tr.DAY,8)
    pred,eff,adj=mix(t,y,pool,aa&bb,states(a),states(b))
    pred["base"]=q
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int((aa&bb).sum()),adjustable=int(adj.sum()),
      pool_size=len(ids),mean_effective_experts=dict(zip(("cross","stale","global"),
        [float(v[v>0].mean()) for v in eff])),active_updates=dict(zip(("cross","stale","global"),
        [int((v>0).sum()) for v in eff])),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
