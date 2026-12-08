"""D1-437: enlarge disagreement support and route only positive expected balanced gains."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.frontier400_d1 import IDS
PROTOCOL="02f781e01c2d65a30ce51a3d873e92cb6874c66c"
def contrast(a):
    s=abs(a[:,:,3]-a[:,:,0]);x=s[:,:8].sum(1);y=s[:,8:].sum(1)
    return (y-x)/np.maximum(x+y,1e-14)
def predict(a,y,b):
    mu=a.mean(0);sd=np.maximum(1.,a.std(0));u=(a-mu)/sd
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y-y.mean())/len(u))
    return y.mean()+u@f,y.mean()+(b-mu)/sd@f
NEW=(423,424,425,426,427,428,429,431,432,433,435)
def cutoff(c,d):
    return c[1-d.astype(int)]/c.sum()
def check():
    np.testing.assert_equal(cutoff(np.array([2,3]),np.array([False,True])),[.6,.4])
    a=np.array([0,1,1,0],bool);b=np.array([0,0,1,1],bool)
    assert (b&~a).sum()==1
    x=np.arange(20)[:,None];y=np.resize([0.,1.],20)
    old=predict(x[:10],y[:10],x[10:])[1];y[10:]=1-y[10:]
    np.testing.assert_equal(old,predict(x[:10],y[:10],x[10:])[1])
def run(out):
    check();dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"));assert len(t)==1826 and t.max()<tr.END
    cls=np.bincount(y.astype(int),minlength=2);wt=.5/cls[y.astype(int)]
    base=q>p;canfix=base!=y;ba=float(wt[~canfix].sum());seen=set();pools=[];pins={}
    for i in (*IDS,*NEW):
        f=Path(f"daily{i}/a/private_predictions.npz");pins[str(i)]=sha256(f.read_bytes()).hexdigest()
        with np.load(f) as a:
            for k,v in (("t",t),("y",y),("prior",p),("base",q)):np.testing.assert_equal(a[k],v)
            s=a["cross"]
        key=np.packbits(s>p).tobytes()
        if key in seen:continue
        seen.add(key);pools.append(s)
    n0=len({np.packbits(v>p).tobytes() for v in pools[:len(IDS)]})
    assert n0==len(IDS)
    def votes(a):
        s=np.column_stack(a);d=(s>p[:,None])!=base[:,None];k=d.sum(1)
        alt=np.where(k>0,(s*d).sum(1)/np.maximum(1,k),q)
        np.testing.assert_equal((alt>p)!=base,k>0)
        return k,alt,k/s.shape[1]
    n,a,v=votes(pools[:n0]);j,b,w=votes(pools);only=(j>0)&(n==0)
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1);s,ok=source(ht,hx,t-tr.DAY-2*tr.H1);c=contrast(s);m=abs(q-p)
    pred={k:q.copy() for k in ("base","cross","old","no_shape","new_disabled")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);trained=False
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        trn=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        tr0=trn&(n>0);tr1=trn&(j>0);e1=ev&(j>0)
        if min(tr0.sum(),tr1.sum())<90 or not e1.any():continue
        cl=np.bincount(y[trn].astype(int),minlength=2);assert cl.min()>0
        th=cutoff(cl,base);adj|=e1;trained=True
        for kn,x,aa,kk,z in (("cross",np.c_[m,w,c],b,j,tr1),("no_shape",np.c_[m,w],b,j,tr1),
                               ("old",np.c_[m,v,c],a,n,tr0)):
            e=ev&(kk>0)
            if not e.any():continue
            _,s=predict(x[z],canfix[z].astype(float),x[e])
            pred[kn][e]=np.where(s>th[e],aa[e],q[e])
        pred["new_disabled"][ev]=np.where(only[ev],q[ev],pred["cross"][ev])
    assert trained and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    def counts(mask):
        r=mask&canfix;h=mask&~canfix
        return dict(flips=int(mask.sum()),repairs=np.bincount(y[r].astype(int),minlength=2).tolist(),
             harms=np.bincount(y[h].astype(int),minlength=2).tolist(),perfect_veto=float(ba+wt[r].sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive_sha256=pins,h1_sha256=tr.SOURCE,reference_sha256=ref,class_counts=cls.tolist(),
      support={k:counts(z) for k,z in (("old",n>0),("all",j>0),("only_new",only),
        ("adjusted_all",adj),("adjusted_old",adj&(n>0)),("adjusted_only_new",adj&only))},
      changes={k:dict(total=counts((v>p)!=base),only_new=counts(((v>p)!=base)&only)) for k,v in pred.items()},
      old_size=n0,expanded_size=len(pools),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
