"""Causal two-voice interval syntax with duration-preserving reversal."""
import json
import sys
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL={"h1":"8dd39762ca3c2c2dadfac457471f33877a9b5b87","d1":"4bb0f28d1bf92de2877cb84f5ff13c95fe60cc1d"}
def runs(a):
    d=np.diff(np.r_[False,a,False].astype(np.int8))
    return [(lo,hi) for lo,hi in zip(np.flatnonzero(d==1),np.flatnonzero(d==-1)) if hi-lo>=2]
def pairs(a,b):
    v=np.zeros(4)
    for i,j in a:
        for k,l in b:
            if j<k or l<i: s=0
            elif j==k or l==i: s=3
            elif (i<=k and l<=j) or (k<=i and j<=l): s=1
            else: s=2
            v[s]+=1
    return v/max(1,len(a)*len(b))
def encode(x):
    op,hi,lo,cl=x.transpose(2,0,1)
    up=np.diff(np.round(hi-np.maximum(op,cl),12),axis=1)>0
    dn=np.diff(np.round(np.minimum(op,cl)-lo,12),axis=1)>0
    m=np.zeros((len(x),6)); s=np.zeros((len(x),4)); r=s.copy()
    for i,(a,b) in enumerate(zip(up,dn)):
        u,v=runs(a),runs(b)
        w=[(15-l,15-k) for k,l in v][::-1]
        assert [l-k for k,l in v]==[l-k for k,l in reversed(w)]
        m[i]=[a.mean(),b.mean(),len(u)/7,len(v)/7,sum(l-k for k,l in u)/15,sum(l-k for k,l in v)/15]
        s[i],r[i]=pairs(u,v),pairs(u,w)
    return m,s,r
def check():
    assert pairs([(3,9)],[(4,8)])[1]==pairs([(3,9)],[(7,11)])[2]==1
    assert pairs([(3,9)],[(9,12)])[3]==1
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    x[:,1]+=np.sin(np.arange(80));o=t[[55]]
    f,a=source(t,x,o);x[56:,:4]*=10;g,b=source(t,x,o)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(g))
def run(h,out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    if h=="h1":
        dt,ref=tr.hourly(Path("."),54);step=tr.H1;lag=tr.H1;min_fit=720;n=43800;k="cut"
    else:
        dt,ref=tr.daily_record(Path("."),38);step=tr.DAY;lag=tr.DAY+2*tr.H1;min_fit=90;n=1826;k="additive"
    t,y,p,q=(dt[l] for l in ("t","y","prior",k));assert len(t)==n and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-lag);m,s,r=encode(x)
    obs=dict(cross=np.c_[m,s],mirrored=np.c_[m,r],overlap=np.c_[m,s[:,1:3].sum(1)],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*step);ev=ok&(mo==d)
        if train.sum()<min_fit or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL[h],implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      nesting=int((s[adj,1]>0).sum()),crossing=int((s[adj,2]>0).sum()),
      different_words=int((s[adj]!=r[adj]).any(1).sum()),
      changed_vs_mirrored=int(((pred["cross"]>p)!=(pred["mirrored"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    assert sys.argv[1] in PROTOCOL
    run(sys.argv[1],Path(sys.argv[2]))
