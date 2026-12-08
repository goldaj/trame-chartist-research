"""D1-609: deletion sensitivity of typed alternating clauses."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="a39c26c9c1ac970917ad3d1e8b5f2e4d50f8290b"
def runvec(a,b):
    count=score=best=opened=first=prev=0
    for v,w in zip(a,b):
        if opened and (v==0 or v==prev):
            count+=1;score+=first;best=max(best,opened);opened=0
        if not v:continue
        if not opened:first=int(v*w)
        opened+=1;prev=v
    return np.array([count/16,max(best,opened)/16,score/max(1,count),opened/16])
def damage(a,b):
    baseline=runvec(a,b);rep=[];neutral=[]
    for i in range(len(a)):
        z=a.copy();w=b.copy();z[i]=0;w[i]=0
        neutral.append(abs(runvec(z,w)-baseline))
        rep.append(abs(runvec(np.delete(a,i),np.delete(b,i))-baseline))
    r=np.asarray(rep);s=np.asarray(neutral)
    single=r[-4]
    return np.r_[baseline,r.mean(0),r.max(0)],np.r_[baseline,s.mean(0),s.max(0)],np.r_[baseline,single,single],baseline
def check():
    a=np.array([1,-1,1,-1]);b=np.array([1,1,-1,-1]);w=np.ones_like(a)
    assert sorted(a)==sorted(b) and not np.array_equal(runvec(a,w),runvec(b,w))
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
    arms=[damage(v,w) for v,w in zip(b,z)]
    labs={k:np.asarray([row[i] for row in arms]) for i,k in enumerate(("cross","neutral","single","intact"))}
    fs={k:np.c_[f,v] for k,v in labs.items()};fs["margins"]=f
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
      different_from_neutral=int(np.any(labs["cross"]!=labs["neutral"],axis=1).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
