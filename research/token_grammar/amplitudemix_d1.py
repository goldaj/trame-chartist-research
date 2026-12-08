"""D1-550: factored magnitude and sign, no realized test-time amplitude."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="c40a40210d94b71bf64b5fa62b01138d2dae21e6"
def lin(x,y,trn,test):
    a=x[trn];mu=a.mean(0);sd=np.maximum(1.,a.std(0));u=(a-mu)/sd
    target=y[trn];offset=target.mean()
    w=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(target-offset)/len(u))
    return offset+((x[test]-mu)/sd)@w
def split(m,train):return m>np.median(m[train])
def model(f,d,y,q,train,ev):
    z=split(d,train);lo=train&~z;hi=train&z
    if min(lo.sum(),hi.sum())<30:return None
    h=lin(f,y-q,hi,ev);l=lin(f,y-q,lo,ev)
    w=np.clip(lin(f,z,train,ev),0,1);u=np.clip(lin(f[:,4:],z,train,ev),0,1)
    j=z[train].mean();gr=np.full(len(h),j)
    weights=dict(cross=w,constant=gr,amps=u)
    result={k:np.clip(q[ev]+t*h+(1-t)*l,0,1) for k,t in weights.items()}
    result["ridge"]=np.clip(q[ev]+lin(f,y-q,train,ev),0,1)
    return result,weights,z[ev],j
def check():
    rng=np.random.default_rng(20261208);x=rng.normal(size=(100,8))
    y=np.arange(100)%2;d=np.arange(100,dtype=float);q=np.full(100,.5)
    train=np.arange(100)<80;ev=~train
    a=model(x,d,y,q,train,ev);d[ev]=0;y[ev]=1-y[ev]
    b=model(x,d,y,q,train,ev)
    for i in (0,1):
        for k in a[i]:np.testing.assert_equal(a[i][k],b[i][k])
    assert not split(np.ones(100),train).any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    pool=dict(zip(ht,hx[:,3]));v=np.array([pool[i] for i in t]);o=np.array([pool[i-tr.DAY] for i in t])
    np.testing.assert_equal(v>o,y.astype(bool));d=abs(np.log(v/o))
    u=np.round(x[:,:,3]-x[:,:,0],12).reshape(-1,4,4)
    a=abs(u).sum(2);f=np.c_[u.sum(2)/np.maximum(a,1e-14),a/np.maximum(a.sum(1,keepdims=True),1e-14)]
    pred={k:q.copy() for k in ("base","cross","constant","amps","ridge")};adj=np.zeros(len(t),bool);mo=tr.month(t)
    aux={k:[] for k in ("cross","constant","amps")};lab=[];pr=[]
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        z=model(f,d,y,q,train,ev)
        if z is None:continue
        a,b,g,j=z;adj|=ev;lab.extend(g.tolist());pr.extend([j]*int(ev.sum()))
        for k,v in a.items():pred[k][ev]=v
        for k,v in b.items():aux[k].extend(v.tolist())
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    def evaluate(v):
        return dict(brier=float(np.mean((np.array(v)-lab)**2)),
                    ba=float(tr.ba(tr.confusion(np.asarray(lab),np.asarray(v),np.asarray(pr)).sum(0))))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      auxiliary_amplitude={k:evaluate(v) for k,v in aux.items()},
      direction_changed_vs_constant=int(((pred["cross"]>p)!=(pred["constant"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
