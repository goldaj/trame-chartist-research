"""H1-689: irrevocably emitted lattice return tokens."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="40c523fb19d666a568910c3a3fcb682fde1ae57c"
def scan(b,w,erase=True):
    x=y=0;trail=[(0,0)];closed=[]
    for i,(dx,dy) in enumerate(zip(b,w)):
        if not (dx or dy):continue
        x+=int(dx);y+=int(dy);u=(x,y)
        prev=next((k for k in range(len(trail)-1,-1,-1) if trail[k]==u),None)
        if prev is not None:
            v=trail[prev:]+[u]
            area=sum(a*d-b*c for (a,b),(c,d) in zip(v,v[1:]))
            closed.append((i,area))
            if erase:
                trail=trail[:prev+1]
                continue
        trail.append(u)
    return closed,trail
def pack(b,w,erase=True):
    m,v=scan(b,w,erase)
    return [len(m)/16,sum(a for _,a in m)/256,(len(b)-1-m[-1][0])/16 if m else 1.,
            (len(v)-1)/16,v[-1][1]/16]
def fields(x):
    b,w=word(x).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),w.mean(1),abs(w).mean(1)]
    delay=np.c_[np.zeros(len(w),dtype=w.dtype),w[:,:-1]]
    fs={key:np.c_[m,np.array([pack(u,v,erase) for u,v in zip(b,channel)])]
        for key,(channel,erase) in dict(cross=(w,True),noerase=(w,False),lag=(delay,True)).items()}
    fs["margins"]=m
    return fs
def check():
    a=[1,0,-1,0];w=[0,1,0,-1];b=[1,-1,0,0];z=[0,0,1,-1]
    assert sorted(zip(a,w))==sorted(zip(b,z)) and scan(a,w)[0]==[(3,2)] and scan(b,z)[0]==[(1,0),(3,0)]
    for erase in (True,False):
        for k in range(len(a)+1):assert scan(a[:k],w[:k],erase)[0]==[e for e in scan(a,w,erase)[0] if e[0]<k]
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
