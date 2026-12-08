"""D1-576: early emission with majority that no completion can change."""
from hashlib import sha256
import itertools,json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="bbc2fe1022d6bdd964eebc6ec6ec707830ee02c7"
def parse(x,mode):
    n,k=x.shape
    used=np.zeros(n,int);nxt=np.full(n,4);total=used.copy();can=used.copy().astype(bool)
    events=np.zeros((n,k),int);votes=events.copy();ct=used.copy()
    for i,b in enumerate(x.T):
        used+=1;total+=b
        can|=(used==3)&(abs(total)>1)
        close=(used==nxt)|((mode=="bound")&(abs(total)>4-used))
        events[:,i]=np.where(close,used,0);votes[:,i]=np.where(close,np.sign(total),0)
        ct+=close
        if mode=="lag":nxt=np.where(close,np.where(can,3,4),nxt)
        elif mode=="alternate":nxt=np.where(close,np.where(ct%2,3,4),nxt)
        total=np.where(close,0,total);used=np.where(close,0,used);can&=~close
        assert np.all(events[:,:i+1].sum(1)+used==i+1)
    return events,votes,used
def pack(out):
    e,v,u=out;k=e.shape[1];last=np.where(e>0,np.arange(k),-1).max(1)
    return np.c_[(e>0).mean(1),(e==3).sum(1)/np.maximum((e>0).sum(1),1),
                 v[np.arange(len(v)),np.maximum(last,0)],v.mean(1),u/k]
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    b=np.round(cl-op,12); span=np.round(hi-lo,12)
    z=np.where(abs(b)>.1*span,np.sign(b),0).astype(int)
    m=np.c_[(z==1).mean(1),(z==-1).mean(1),z[:,-1],b.sum(1)/np.maximum(abs(b).sum(1),1e-14)]
    return m,{k:parse(z,k) for k in ("bound","fixed","alternate","lag")}
def check():
    z=np.array(list(itertools.product((-1,0,1),repeat=4)),int)
    e,v,u=parse(z,"bound")
    assert len(z)==81 and np.all(e[:,0:2]==0)
    ix=e[:,2]==3
    assert ix.sum()==24 and np.array_equal(v[ix,2],np.sign(z[ix].sum(1)))
    np.testing.assert_equal(e[~ix,3],4)
    t=np.array([[1,1,1,-1,1,1,-1,-1,0],[1,1,-1,1,1,1,1,-1,0]])
    for mode in ("bound","fixed","alternate","lag"):
        ev,vo,_=parse(t,mode)
        for k in range(t.shape[1]+1):
            a,b,_=parse(t[:,:k],mode)
            np.testing.assert_equal(a,ev[:,:k]);np.testing.assert_equal(b,vo[:,:k])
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
    obs={("cross" if k=="bound" else k):np.c_[m,pack(v)] for k,v in arms.items()}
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
      closed={k:int((v[0][adj]>0).sum()) for k,v in arms.items()},
      early={k:int((v[0][adj]==3).sum()) for k,v in arms.items()},
      different_words=int((arms["bound"][0][adj]!=arms["fixed"][0][adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_fixed=int(((pred["cross"]>p)!=(pred["fixed"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
