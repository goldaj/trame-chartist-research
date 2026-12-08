from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar import graycycle_h1 as gray
PROTOCOL="469e114d8425d3a1247e3c425c8bd1d4ed83405d"
def trainboost(x,q,y,trn,ev,update):
    z=x[trn];e=x[ev]
    cols=[];flags=[]
    for j in range(z.shape[1]):
        seen=set()
        for h in np.unique(np.quantile(z[:,j],[.25,.5,.75])):
            l=z[:,j]<=h
            k=int(l.sum())
            if k not in seen and min(l.mean(),1-l.mean())>=.05:
                seen.add(k);cols.append(l);flags.append(e[:,j]<=h)
    if not cols:return q[ev].copy(),[]
    L=np.asarray(cols,dtype=float);E=np.asarray(flags)
    n=L.sum(1);m=len(z)-n
    original=y[trn]-q[trn];r=original.copy();p=q[ev].copy();picked=[]
    for _ in range(min(4,len(cols))):
        x0=L@r;x1=r.sum()-x0
        gain=x0*x0/n+x1*x1/m
        gain[picked]=-np.inf
        k=int(gain.argmax());picked.append(k)
        a,b=x0[k]/n[k],x1[k]/m[k]
        p+=.25*np.where(E[k],a,b)
        if update:r-=.25*np.where(L[k]>0,a,b)
    return np.clip(p,0,1),picked
def check():
    gray.check()
    u=np.array([[0,0],[0,1],[1,0],[1,1]]*20)
    t=np.arange(len(u))<60;q=np.full(len(u),.5);y=(u[:,0]|u[:,1]).astype(int)
    a,sel=trainboost(u,q,y,t,~t,True);b,_=trainboost(u,q,y,t,~t,False)
    assert len(sel)==2 and not np.array_equal(a,b)
    y[-1]^=1
    np.testing.assert_equal(a,trainboost(u,q,y,t,~t,True)[0])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=gray.encode(a)
    obs=dict(cross=np.c_[m,z],parallel=np.c_[m,z],ridge=np.c_[m,z],rotate=np.c_[m,w],rot_parallel=np.c_[m,w],rot_ridge=np.c_[m,w])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():
            pred[kn][ev]=tr.fit(x,q,y,train,ev) if kn.endswith("ridge") else trainboost(x,q,y,train,ev,kn in ("cross","rotate"))[0]
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      representation_sha256=sha256(Path(gray.__file__).read_bytes()).hexdigest(),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_ridge=int(((pred["cross"]>p)!=(pred["ridge"]>p)).sum()),
      decisions_vs_parallel=int(((pred["cross"]>p)!=(pred["parallel"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
