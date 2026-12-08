"""D1-574: a realized dialect picks the alphabet of the next word."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="0026251e71f1eabed1684e372697791cd0576d4c"
def contradict(w):
    return w[:,:2].sum(1)*w[:,2:].sum(1)<0
def route(b,w,mode):
    n,k,_=b.shape
    d=np.zeros(n,bool);chosen=np.zeros((n,k),bool);vote=np.zeros((n,k));ends=vote.copy()
    for j in range(k):
        x=np.where(d[:,None],w[:,j],b[:,j])
        chosen[:,j]=d;vote[:,j]=np.sign(x.sum(1));ends[:,j]=(x[:,-1]-x[:,0])/2
        if mode=="self":d=contradict(x)
        elif mode=="bodyroute":d=contradict(b[:,j])
        elif mode=="alternate":d=~d
        elif mode=="wickonly":d=np.ones(n,bool)
        else:d=np.zeros(n,bool)
    return np.c_[vote,ends,chosen],chosen
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.sign(np.round(cl-op,12));w=np.sign(np.round(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)),12))
    m=np.c_[b.mean(1),w.mean(1),b[:,-1],w[:,-1]]
    b,w=b.reshape(-1,4,4),w.reshape(-1,4,4)
    return m,{k:route(b,w,k) for k in ("self","bodyroute","alternate","bodyonly","wickonly")}
def check():
    b=np.array([[[1,1,-1,-1],[1,1,1,1],[1,1,-1,-1]]]);w=np.array([[[1,1,1,1],[-1,-1,1,1],[1,1,1,1]]])
    x=route(b,w,"self")[1];y=route(b,w,"bodyroute")[1]
    assert x[0].tolist()==[False,True,True] and y[0].tolist()==[False,True,False]
    for k in ("self","bodyroute","alternate","bodyonly","wickonly"):
        np.testing.assert_equal(route(b[:,:2],w[:,:2],k)[1],route(b,w,k)[1][:,:2])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    left,l=encode(f);right,r=encode(g);assert a.all() and b.all();np.testing.assert_equal(left,right)
    for k in l:
        for i,j in zip(l[k],r[k]):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,arms=encode(x)
    obs={("cross" if k=="self" else k):np.c_[m,v[0]] for k,v in arms.items()}
    obs["margins"]=m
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
      wick_fields={k:int(v[1][adj].sum()) for k,v in arms.items()},
      self_vs_bodyroute_diff=int((arms["self"][1][adj]!=arms["bodyroute"][1][adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_bodyroute=int(((pred["cross"]>p)!=(pred["bodyroute"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
