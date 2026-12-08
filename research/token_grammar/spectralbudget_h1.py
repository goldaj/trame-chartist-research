from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.lexicalgaps_h1 import encode,check as check_source
PROTOCOL="64645a466f163fe81359c8b1a9d1c705fbeb430f"
R=np.random.default_rng(20261208)
W=(R.normal(size=(64,12))/np.sqrt(12)).T
F=R.uniform(0,2*np.pi,size=64)
def solve(g,h):
    L=g+.1*np.eye(len(h));step=.8/(np.trace(g)+.1)
    w=np.zeros(len(h));checkpoints={}
    for i in range(1,25):
        w=w-step*(L@w-h)
        if i in (4,24):checkpoints[i]=w.copy()
    return checkpoints,np.linalg.solve(L,h)
def features(x,a):
    return np.cos(((x-a.mean(0))/np.maximum(a.std(0),.1))@W+F)
def check():
    check_source()
    g=np.array([[.4,.1],[.1,.2]]);h=np.array([.1,-.2])
    z,w=solve(g,h)
    f=lambda d:.5*d@(g+.1*np.eye(2))@d-d@h
    assert f(w)<f(z[24])<f(z[4])<0.
    x=np.arange(48).reshape(4,12).astype(float);v=features(x[:3],x[:2]);x[3]*=44
    np.testing.assert_equal(v,features(x[:3],x[:2]))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    x=np.c_[m,z]
    pred={k:q.copy() for k in ("base","cross","w8s4","w8s24","w64s4","w64exact","ridge")}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)
        r=y[train]-q[train]
        z1=features(x[train|ev],x[train])
        mask=train[train|ev]
        for width in (8,64):
            v=z1[:,:width]*np.sqrt(2/width)
            a=v[mask];b=v[~mask]
            g=a.T@a/len(a);h=a.T@r/len(a)
            coef,ex=solve(g,h)
            for steps,f in coef.items():
                k="cross" if width==64 and steps==24 else f"w{width}s{steps}"
                pred[k][ev]=np.clip(q[ev]+.5*(b@f),0,1)
            if width==64:pred["w64exact"][ev]=np.clip(q[ev]+.5*(b@ex),0,1)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      decisions_vs_w8_long=int(((pred["cross"]>p)!=(pred["w8s24"]>p)).sum()),
      decisions_vs_w64_short=int(((pred["cross"]>p)!=(pred["w64s4"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
