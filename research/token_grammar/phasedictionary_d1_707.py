"""D1-707: causal local word dictionary by UTC phase."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.rotationshelter_d1 import gather
PROTOCOL="bc1584ced229d1a8b4255d0539250565972c99c3"
PERM=[2,0,4,1,5,3]
def glyphs(x):
    return word(np.log(x[:,:,:4])).reshape(-1,2,4,6).transpose(0,2,3,1)
def match(v,d):
    e=(v[:,None]==d).all(-1)
    l=np.cumprod(e,axis=-1).sum(-1)
    return l.max(1), (l>=3).mean(1)
def extract(v,d):
    a,b=match(v,d)
    return np.c_[a/6,b],a
def check():
    q=np.zeros((1,4,6,2),int);q[:,:,1,0]=1;q[:,:,2,1]=-1
    d=np.repeat(q[:,None],7,axis=1)
    _,a=extract(q,d);_,b=extract(q[:,:,PERM,:],d)
    np.testing.assert_equal(a,6)
    assert (b<6).all()
    np.testing.assert_equal(q.sum(2),q[:,:,PERM,:].sum(2))
    t=np.arange(250)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(len(t),1));o=t[[230]]
    q,ok=gather(t,x,o,24);x[231:]*=30
    r,g=gather(t,x,o,24)
    assert ok.all() and g.all()
    np.testing.assert_equal(glyphs(q),glyphs(r))

def run(out):
    check(); root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1); end=t-tr.DAY
    vs=[];ms=[]
    for j in range(8):
        x,k=gather(ht,hx,end-j*tr.DAY,24);vs.append(glyphs(x));ms.append(k)
    ok=np.all(ms,axis=0);v=vs[0];dic=np.stack(vs[1:],axis=1)
    c,cl=extract(v,dic);z,zl=extract(v,np.roll(dic,2,axis=2))
    r,rl=extract(v[:,:,PERM,:],dic)
    m=np.c_[v.mean(2).reshape(-1,8),abs(v).mean(2).reshape(-1,8)]
    mats=dict(cross=np.c_[m,c],phase=np.c_[m,z],shuffle=np.c_[m,r],margins=m)
    pred={k:q.copy() for k in ("base",*mats)}
    mo=tr.month(t);adj=np.zeros(len(t),bool)
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==h)
        if train.sum()<90 or not ev.any():continue
        assert t[train].max()<t[ev].min()
        adj|=ev
        for k,x in mats.items():pred[k][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      phase_slots=int(cl[ok].size),
      prefix_coverage={k:[int(np.sum(v[ok]>=i)) for i in (1,3,6)] for k,v in (("current",cl),("opposite",zl),("permuted",rl))},
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
