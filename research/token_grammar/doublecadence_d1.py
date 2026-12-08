"""D1-588: a bilateral reversal budget with irreversible cuts."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="8d027bf1788710086023ebc4d8b5f6646e12237b"
def word(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    w=np.round(hi-np.maximum(op,cl)-np.minimum(op,cl)+lo,12)
    return np.stack([np.where(abs(k)>.1*span,np.sign(k),0).astype(int) for k in (b,w)],1)
def scan(b,w,pooled=False):
    counts=[0,0];prev=[0,0];ends=[]
    for i,letters in enumerate(zip(b,w),1):
        for j,s in enumerate(letters):
            if s:
                counts[j]+=int(prev[j]!=0 and s!=prev[j])
                prev[j]=s
        if (sum(counts)>=4 if pooled else min(counts)>=2):
            ends.append((i,*letters,abs(counts[0]-counts[1])))
            counts=[0,0]
    return ends
def fields(ends,n=16):
    tail=ends[-1][0] if ends else 0
    plen=tail-(ends[-2][0] if len(ends)>1 else 0)
    return [len(ends)/n,plen/n,(n-tail)/n,
            sum(r[1] for r in ends)/max(1,len(ends)),sum(r[2] for r in ends)/max(1,len(ends)),
            sum(r[3] for r in ends)/n]
def check():
    b=[1,-1,1,-1,1];w=[1,1,1,1,1]
    assert scan(b,w)==[] and scan(b,w,True)==[(5,1,1,4)]
    assert scan([1,0,-1,1],[1,0,-1,1])==[(4,1,1,0)]
    assert scan([1,-1,1,-1,-1,1],[1,1,-1,-1,1,1])==[(5,-1,1,1)]
    for pooled in (False,True):
        v=b+b;z=w+w[::-1];whole=scan(v,z,pooled)
        for k in range(len(v)+1):
            assert [r for r in whole if r[0]<=k]==scan(v[:k],z[:k],pooled)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1);b,z=word(x).transpose(1,0,2)
    f=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    slow=np.c_[np.zeros(len(z),int),z[:,:-1]]
    labs=dict(cross=[scan(a,c) for a,c in zip(b,z)],pool=[scan(a,c,True) for a,c in zip(b,z)],
              lag=[scan(a,c) for a,c in zip(b,slow)])
    fs={k:np.c_[f,np.array([fields(l) for l in ls])] for k,ls in labs.items()}
    for v in fs.values():np.testing.assert_equal(v[:,:f.shape[1]],f)
    fs["margins"]=f
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==month)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      different_cuts={k:int(sum(adj[i] and [r[0] for r in a]!=[r[0] for r in b] for i,(a,b) in enumerate(zip(labs["cross"],l)))) for k,l in labs.items() if k!="cross"},
      never_closed={k:int(sum(adj[i] and not a for i,a in enumerate(l))) for k,l in labs.items()},
      open_hours={k:int(sum(16-(a[-1][0] if a else 0) for i,a in enumerate(l) if adj[i])) for k,l in labs.items()},
      decisions_vs_pool=int(((pred["cross"]>p)!=(pred["pool"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
