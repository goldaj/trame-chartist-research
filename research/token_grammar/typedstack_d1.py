"""D1-595: noncrossing typed body–wick matching."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="5cc2131908d88ddeb6183bd624e974f654dd81da"
def word(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    w=np.round(hi-np.maximum(op,cl)-np.minimum(op,cl)+lo,12)
    return np.stack([np.where(abs(k)>.1*span,np.sign(k),0).astype(int) for k in (b,w)],1)
def parse(b,w,skip=False,opfirst=False):
    stack=[];closed=[];miss=0
    for i,(x,y) in enumerate(zip(b,w)):
        if opfirst and x:stack.append((i,x))
        if y:
            take=next((k for k in range(len(stack)-1,-1,-1) if stack[k][1]==y),None) if skip else (len(stack)-1 if stack and stack[-1][1]==y else None)
            if take is None:miss+=1
            else:
                j,s=stack.pop(take);closed.append((j,i,s))
        if not opfirst and x:stack.append((i,x))
    return closed,stack,miss
def fields(z):
    p,s,fail=z
    return [len(p)/16,sum(v for _,_,v in p)/16,
            sum(j-i for i,j,_ in p)/(16*max(1,len(p))),
            len(s)/16,sum(v for _,v in s)/16,fail/16]
def check():
    b=[1,-1,0,0];w=[0,0,1,-1]
    assert parse(b,w)==([(1,3,-1)],[(0,1)],1)
    assert parse(b,w,True)==([(0,2,1),(1,3,-1)],[],0)
    assert parse([1],[1])[0]==[] and parse([1],[1],opfirst=True)[0]==[(0,0,1)]
    for skip,flip in ((False,False),(True,False),(False,True)):
        whole=parse(b,w,skip,flip)[0]
        for k in range(5):assert parse(b[:k],w[:k],skip,flip)[0]==[e for e in whole if e[1]<k]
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
    labs=dict(cross=[parse(a,c) for a,c in zip(b,z)],leap=[parse(a,c,skip=True) for a,c in zip(b,z)],
              samehour=[parse(a,c,opfirst=True) for a,c in zip(b,z)])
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
      different_matches={k:int(sum(adj[i] and a[0]!=b[0] for i,(a,b) in enumerate(zip(labs["cross"],l)))) for k,l in labs.items() if k!="cross"},
      matches={k:int(sum(len(a[0]) for i,a in enumerate(l) if adj[i])) for k,l in labs.items()},
      changed_vs_leap=int(((pred["cross"]>p)!=(pred["leap"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
