"""D1-611: pre-suffix local code selection with two separate objectives."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="5a4d0c20c218027ce222d4c9e8e1ba6719ee65ce"
def encode(v):
    u=v[:72]+1;tail=v[72:]+1;prev=v[71:-1]+1
    count=np.bincount(u,minlength=3)+1
    p=np.tile(count/count.sum(),(16,1))
    tab=np.bincount(3*u[:-1]+u[1:],minlength=9).reshape(3,3)+1
    q=(tab/tab.sum(1,keepdims=True))[prev]
    k=np.arange(16);a=-np.log2(p[k,tail]);b=-np.log2(q[k,tail])
    choose=b[:8].sum()<a[:8].sum()
    def features(d,s):
        x=s[8:]
        return [x.mean(),x[-1],np.mean(x*(tail[8:]-1)),(d[8:,2]-d[8:,0]).mean()]
    g,h=features(p,a),features(q,b)
    ma=np.stack([a[8:],b[8:]])
    z=np.stack([p.argmax(1)[8:]==tail[8:],q.argmax(1)[8:]==tail[8:]])
    return np.array([h if choose else g,g,h,g if choose else h]),ma,z,int(choose)
def grid(t,x,end):
    want=end[:,None]-np.arange(87,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,want),len(t)-1)
    return np.log(x[j,:4]),(t[j]==want).all(1)
def check():
    a=np.tile([-1,1],44);u=a.copy();u[:72]=np.sort(a[:72])
    v,loss,_,k=encode(a);w,r,_,l=encode(u)
    assert sorted(u[:72])==sorted(a[:72]) and np.array_equal(loss[0],r[0]) and not np.array_equal(loss[1],r[1])
    v2=a.copy();v2[80:]=0
    assert k==encode(v2)[-1]==1 and l==0
    t=np.arange(110)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(110,1))
    end=t[[95]];f,a=grid(t,x,end);g=x.copy();g[96:,:4]*=10;g,b=grid(t,g,end)
    assert a.all() and b.all();np.testing.assert_equal(word(f),word(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=grid(ht,hx,t-tr.DAY-2*tr.H1);b,z=word(x).transpose(1,0,2)
    d=b[:,-16:];w=z[:,-16:]
    m=np.c_[d.mean(1),abs(d).mean(1),d[:,-4:].mean(1),abs(d[:,-4:]).mean(1),
            w.mean(1),abs(w).mean(1),w[:,-4:].mean(1),abs(w[:,-4:]).mean(1)]
    encoded=[encode(v) for v in b]
    ff=np.stack([v[0] for v in encoded]);loss=np.stack([v[1] for v in encoded]);hit=np.stack([v[2] for v in encoded])
    c=np.array([v[3] for v in encoded])
    fs={k:np.c_[m,ff[:,i]] for i,k in enumerate(("cross","global","transition","opposite"))}
    fs["margins"]=m
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      transition_selections=int(c[adj].sum()),
      aux={k:dict(bits=float(loss[np.arange(len(t))[adj],v[adj]].mean()),accuracy=float(hit[np.arange(len(t))[adj],v[adj]].mean()))
           for k,v in dict(cross=c,global_code=np.zeros_like(c),transition=np.ones_like(c),opposite=1-c).items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
