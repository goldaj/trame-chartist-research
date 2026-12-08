"""H1-508: one causal residual split over four candle ratios."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="e459b0feb90772e6c65e39669f59f013bcdbbed1"
def div(a,b):
    return np.divide(a,b,out=np.zeros_like(a),where=b>0)
def token(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0);b=cl-op
    low=np.minimum(op,cl)-lo;high=hi-np.maximum(op,cl);r=hi-lo
    top=hi.max(1);bot=lo.min(1)
    return np.clip(np.c_[div(b.sum(1),abs(b).sum(1)),
               div((low-high).sum(1),(low+high).sum(1)),
               div(r[:,8:].sum(1)-r[:,:8].sum(1),r.sum(1)),
               div(2*cl[:,-1]-top-bot,top-bot)],-1,1)
def stump(a,u,b,split=True):
    n=len(u);s=u.sum();v=np.full(len(b),s/(n+720));best=0.;key=None
    if split:
        for i in range(a.shape[1]):
            for h in (-.5,-.25,.25,.5):
                m=a[:,i]<=h;k=m.sum()
                if min(k,n-k)<120:continue
                l=u[m].sum();r=s-l
                g=l*l/(k+720)+r*r/(n-k+720)-s*s/(n+720)
                if g>best:
                    best=g;key=(i,h);v=np.where(b[:,i]<=h,l/(k+720),r/(n-k+720))
    return v,key
def check():
    a=np.tile(np.r_[np.full(200,-.4),np.full(200,-.1)],(4,1)).T
    u=np.r_[np.full(200,-.3),np.full(200,.3)]
    p,k=stump(a,u,a[:4]);assert k==(0,-.25) and (p<0).all()
    x=np.tile([10.,14.,8.,12.,1.],(80,1));t=np.arange(80)*tr.H1;o=t[[55]]
    f,a=source(t,x,o);g,k=source(t,x,o+tr.H1)
    x[56]=[12.,14.,8.,9.,1.];y,b=source(t,x,o);z,j=source(t,x,o+tr.H1)
    assert a.all() and b.all() and k.all() and j.all()
    np.testing.assert_equal(token(f),token(y));assert np.any(token(g)!=token(z))
    z=np.array([[[0.,2.,-1.,1.]]*16]);w=z.copy();w[0,0,[0,3]]=w[0,0,[3,0]]
    np.testing.assert_equal(token(z)[:,1:],token(w)[:,1:]);assert token(z)[0,0]!=token(w)[0,0]
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1);b,bk=source(ht,hx,t-25*tr.H1)
    ok&=bk;z,w=token(a),token(b);pred={k:q.copy() for k in ("base","cross","lag","ridge","intercept")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);keys={}
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in (("cross",z),("lag",w),("intercept",z)):
            v,key=stump(x[train],y[train]-q[train],x[ev],kn!="intercept")
            if kn=="cross":
                kk=str(key);keys[kk]=keys.get(kk,0)+1
            pred[kn][ev]=np.clip(q[ev]+.5*v,0,1)
        pred["ridge"][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    d0=q>p;dc=pred["cross"]>p
    doc=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
         h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
         cut_choices=keys,repairs=int(((d0!=y)&(dc==y)).sum()),harms=int(((d0==y)&(dc!=y)).sum()),
         pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(doc,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
