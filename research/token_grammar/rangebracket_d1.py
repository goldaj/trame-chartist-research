"""D1-424: use the common intersection to close an hourly clause."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="1b11d5d93814c34bbe2123def6d062b56bb7345e"
def parse(lo,hi,fixed=False):
    a,b=lo[0],hi[0];j=0;last=0;s=[];bounds=[]
    for i,(l,h) in enumerate(zip(lo[1:],hi[1:]),1):
        if (i%4==0 if fixed else (l>b or h<a)):
            if fixed:s.append(np.sign(l+h-hi[j:i].max()-lo[j:i].min()))
            else:s.append(1 if l>b else -1)
            last=i-j;j=i;bounds.append(i);a,b=l,h
        else:a,b=max(a,l),min(b,h)
    width=hi.max()-lo.min()
    return np.array([len(s)/15,sum(s)/max(1,len(s)),last/16,(len(lo)-j)/16,max(0,b-a)/max(width,1e-14)]),bounds
def pack(a,fixed=False):
    pairs=[parse(x[:,2],x[:,1],fixed) for x in a]
    return np.array([p[0] for p in pairs]),[p[1] for p in pairs]
def check():
    lo=np.array([0.,1.,2.,3.]);hi=lo+2
    x,b=parse(lo,hi);assert b==[3] and x[1]==1 and x[2]==3/16
    ix=[2,0,1,3];z,c=parse(lo[ix],hi[ix]);assert b==c
    ix=[0,2,3,1];z,c=parse(lo[ix],hi[ix]);assert b!=c
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54]*=2;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(pack(f)[0],pack(y)[0])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    b=a[:,:,3]-a[:,:,0];hi=a[:,:,1].max(1);lo=a[:,:,2].min(1)
    margins=np.c_[b.sum(1)/np.maximum(abs(b).sum(1),1e-14),
                 (2*a[:,-1,3]-hi-lo)/np.maximum(hi-lo,1e-14)]
    ix=np.r_[np.random.default_rng(20261208).permutation(15),15]
    z,zb=pack(a);w,wb=pack(a[:,ix]);f,fb=pack(a,True)
    obs=dict(cross=np.c_[margins,z],permuted=np.c_[margins,w],fixed=np.c_[margins,f],margins=margins)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      permutation=ix.tolist(),different_boundaries=int(sum(zb[i]!=wb[i] for i in np.flatnonzero(adj))),
      mean_boundaries={k:float(np.mean([len(u[i]) for i in np.flatnonzero(adj)])) for k,u in zip(("cross","permuted","fixed"),(zb,wb,fb))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
