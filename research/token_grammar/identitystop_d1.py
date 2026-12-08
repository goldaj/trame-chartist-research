"""D1-602: identity-triggered noncommutative phrase boundaries."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="f8a727482efe93632f9e44aa5a6bf384152312fc"
def parse(b,w,mode="cross"):
    r=0;s=1;a=0;closed=[]
    for i,(u,v) in enumerate(zip(b,w)):
        k=-1 if v else 1
        r=((r if mode=="commutative" else k*r)+u+v)%4;s*=k
        stop=(i in (3,7,11)) if mode=="fixed" else (s==1 and r==0 and i-a+1>=2)
        if stop:
            closed.append((a,i));r=0;s=1;a=i+1
    return closed,a,r,s
def pack(b,w,mode="cross"):
    c,a,r,o=parse(b,w,mode)
    return [len(c)/8,(len(b)-a)/16,(c[-1][1]-c[-1][0]+1)/16 if c else 0.,
            [1,0,-1,0][r],[0,1,0,-1][r],o]
def check():
    a=[1,-1,-1,-1];w=[0,0,1,1]
    b=[1,-1,-1,-1];v=[0,1,0,1]
    assert sorted(zip(a,w))==sorted(zip(b,v)) and pack(a,w)!=pack(b,v)
    for mode in ("cross","fixed","commutative"):
        whole=parse(a,w,mode)[0]
        for k in range(len(a)+1):assert parse(a[:k],w[:k],mode)[0]==[e for e in whole if e[1]<k]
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
    d=np.array([pack(v,w) for v,w in zip(b,z)])
    rotated=np.array([pack(v,w) for v,w in zip(np.roll(b,8,axis=1),np.roll(z,8,axis=1))])
    commutative=np.array([pack(v,w,"commutative") for v,w in zip(b,z)])
    fixed=np.array([pack(v,w,"fixed") for v,w in zip(b,z)])
    fs=dict(cross=np.c_[f,d],rotation=np.c_[f,rotated],commutative=np.c_[f,commutative],fixed=np.c_[f,fixed],margins=f)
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
      feature_rows_changed={k:int(np.any(v!=d,axis=1).sum()) for k,v in (("rotation",rotated),("fixed",fixed),("commutative",commutative))},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
