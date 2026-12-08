"""H1-696: append-only typed dyadic merges."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="d6248479feef2cd84e4c10e6c639f828d784c99b"
def sign(x):return (x>0)-(x<0)
def scan(b,w,mode="both"):
    stack=[];events=[]
    for i,(u,v) in enumerate(zip(b,w)):
        stack.append((i,1,int(u),int(v)))
        while len(stack)>1:
            a,n,x,y=stack[-2];c,m,z,t=stack[-1]
            assert a+n==c
            if n!=m or (mode!="all" and x*z<=0) or (mode=="both" and y*t<=0):break
            stack[-2:]=[(a,n+m,x+z,y+t)]
            events.append((i,n+m,sign(x+z)))
    return stack,events
def pack(b,w,mode="both"):
    s,e=scan(b,w,mode)
    return [v/16 for k in (2,4,8,16) for v in (sum(j==k for _,j,_ in e),sum(x for _,j,x in e if j==k))]+[s[-1][1]/16,len(s)/16]
def fields(x):
    b,w=word(x).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            w.mean(1),abs(w).mean(1),w[:,-4:].mean(1),abs(w[:,-4:]).mean(1)]
    delay=np.c_[np.zeros(len(w),dtype=w.dtype),w[:,:-1]]
    fs={key:np.c_[m,np.array([pack(u,v,mode) for u,v in zip(b,channel)])] for key,(channel,mode) in
        dict(cross=(w,"both"),body=(w,"body"),all=(w,"all"),lag=(delay,"both")).items()}
    fs["margins"]=m
    return fs
def check():
    a=[1,1,-1,-1];b=[1,-1,1,-1];w=[1,1,1,1]
    assert sorted(zip(a,w))==sorted(zip(b,w)) and len(scan(a,w)[1])==2 and len(scan(b,w)[1])==0
    assert len(scan(a,w,"all")[1])==3
    for mode in ("both","body","all"):
        full=scan(a,w,mode)[1]
        for k in range(len(a)+1):
            v,e=scan(a[:k],w[:k],mode)
            assert e==[x for x in full if x[0]<k]
            assert sum(x[1] for x in v)==k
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
      active_depth_on_adjustable={s:int(np.count_nonzero(fs["cross"][adj,8+2*i])) for i,s in enumerate((2,4,8,16))},
      feature_rows_changed={k:int(np.any(v[adj,8:]!=fs["cross"][adj,8:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
