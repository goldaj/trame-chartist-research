"""D1-567: bounds over allowed OHLC barrier word orders."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="470f02c44039edb3f56fc713dd9ccce231c2faab"
from itertools import product
def paths(c,mode):
    if c==0:return [()]
    if c==1:return [(1,)]
    if c==2:return [(2,)]
    return [(1,2),(2,1)] if mode=="both" else ([(1,2)] if mode=="upper" else [(2,1)])
def bounds(codes,mode="both"):
    n=len(codes);lo=np.full((n,3),1000,dtype=int);hi=-lo.copy()
    lo[:,0]=0;hi[:,0]=0
    for marks in codes.T:
        nl=np.full_like(lo,1000);nh=-nl.copy()
        for code in range(4):
            keep=marks==code
            for seq in paths(code,mode):
                for i in range(3):
                    g=keep&(hi[:,i]>=0)
                    k=(seq[-1] if seq else i)
                    d=int(bool(seq) and i not in (0,seq[0]))+int(len(seq)>1)
                    nl[g,k]=np.minimum(nl[g,k],lo[g,i]+d)
                    nh[g,k]=np.maximum(nh[g,k],hi[g,i]+d)
        lo,hi=nl,nh
    return lo.min(1),hi.max(1),hi>=0
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    u=hi[:,4:]>hi[:,:4].max(1,keepdims=True)
    l=lo[:,4:]<lo[:,:4].min(1,keepdims=True)
    c=u.astype(int)+2*l.astype(int)
    b=np.round(cl[:,4:]-op[:,4:],12)
    m=np.c_[u.mean(1),l.mean(1),(u&l).mean(1),np.sign(b[:,-1]),b.sum(1)/np.maximum(abs(b).sum(1),1e-14)]
    def marks(z):
        a,b,states=z
        return np.c_[(a+b)/46,(b-a)/23,states[:,1].astype(int)-states[:,2],states[:,1]&states[:,2]]
    return m,marks(bounds(c)),marks(bounds(c,"upper")),marks(bounds(c,"lower")),c
def check():
    w=np.array(list(product(range(4),repeat=5)))
    lo,hi,last=bounds(w)
    for i,x in enumerate(w):
        scores=[];end=set()
        for clauses in product(*(paths(c,"both") for c in x)):
            s=sum(clauses,());scores.append(sum(a!=b for a,b in zip(s,s[1:])));end.add(s[-1] if s else 0)
        assert lo[i]==min(scores) and hi[i]==max(scores) and end==set(np.flatnonzero(last[i]))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]];f,a=source(t,x,o-2*tr.H1);x[54:,:4]*=10;g,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    m,seq,shift,reverse,c=encode(x)
    obs=dict(cross=np.c_[m,seq],rotate=np.c_[m,shift],margins=m,lower=np.c_[m,reverse])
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
      double_bar_count=int((c[adj]==3).sum()),alternation_bound_open=int((seq[adj,1]>0).sum()),
      terminal_ambiguous=int((seq[adj,3]>0).sum()),max_interval_width=int(round(seq[adj,1].max()*23)),
      different_words=int((seq[adj]!=shift[adj]).any(1).sum()),
      changed_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      changed_vs_rotation=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
