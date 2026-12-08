"""H1-686: causal piecewise feasible-slope phrase encoding."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="3b90add37f990b70485f629bc0bad94345d16778"
def parse(c,r,k=.5,fixed=False):
    a=0;lo=-float("inf");hi=float("inf");closed=[]
    for i in range(1,len(c)):
        rr=k*r[a];delta=c[i]-c[a];steps=i-a
        ll=max(lo,(delta-rr)/steps);hh=min(hi,(delta+rr)/steps)
        if i%4==0 if fixed else ll>hh+1e-12:
            closed.append((a,i-1,i));a=i;lo=-float("inf");hi=float("inf")
        else:lo,hi=ll,hh
    return closed,a
def features(c,r,k=.5,fixed=False):
    cl,a=parse(c,r,k,fixed)
    def ratio(a,b):return (c[b]-c[a])/max(1e-12,sum(r[a:b+1]))
    return [len(cl)/16,sum(c[j]-c[i] for i,j,_ in cl)/max(1e-12,sum(r)),
            ratio(*cl[-1][:2]) if cl else 0.,ratio(a,len(c)-1),(len(c)-a)/16]
def fields(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    r=np.round(hi-lo,12);dc=np.round(np.diff(cl,axis=1),12)
    c=np.c_[np.zeros(len(cl)),np.cumsum(dc,axis=1)]
    s=np.maximum(r.sum(1),1e-12)
    body=np.divide(cl-op,r,out=np.zeros_like(op),where=r>1e-12)
    m=np.c_[c[:,-1]/s,(dc>0).mean(1),body.mean(1),r[:,-4:].sum(1)/s]
    rot_c=np.c_[np.zeros(len(c)),np.cumsum(np.roll(dc,8,axis=1),axis=1)]
    rot_r=np.c_[r[:,0],np.roll(r[:,1:],8,axis=1)]
    fs={key:np.c_[m,np.array([features(w,q,k,fix) for w,q in zip(cs,rs)])]
        for key,(cs,rs,k,fix) in dict(cross=(c,r,.5,False),wide=(c,r,1.,False),
        fixed=(c,r,.5,True),rotation=(rot_c,rot_r,.5,False)).items()}
    fs["margins"]=m
    return fs
def check():
    c=[0,1,2,1,0];d=[0,1,0,1,0];r=[1]*5
    assert sorted(np.diff(c))==sorted(np.diff(d)) and features(c,r)!=features(d,r)
    for k in range(1,6):assert parse(c[:k],r[:k])[0]==[e for e in parse(c,r)[0] if e[2]<k]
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
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      feature_rows_changed={k:int(np.any(v[adj,4:]!=fs["cross"][adj,4:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
