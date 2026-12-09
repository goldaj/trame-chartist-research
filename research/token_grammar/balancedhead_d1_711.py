"""D1-711: balance direction classes in the D1-708 auxiliary classifier."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.rotationshelter_d1 import gather
PROTOCOL="e64f2aebae5f55d32e78bc5e979001cfb5c0484c"
def divide(a,b):
    return np.divide(a,b,out=np.zeros_like(a),where=b>1e-14)
def feature(a):
    s=np.log(a.reshape(-1,4,6,5)[:,:,:,:4])
    o,h,l,c=s.transpose(3,0,1,2)
    raw=c-o
    r=np.diff(np.concatenate((o[:,:,:1],c),axis=2),axis=2)
    rng=(h-l).sum(2)
    return np.stack((divide(r.sum(2),abs(r).sum(2)),divide(rng-abs(raw).sum(2),rng),np.sign(raw).mean(2)),2).reshape(-1,12)
def aux(a):
    h=a[:,:,1].argmax(1);l=a[:,:,2].argmin(1)
    return np.sign(h-l)+1
def soft(l):
    l=l-l.max(1,keepdims=True)
    s=np.exp(l)
    return s/s.sum(1,keepdims=True)
def train(z,xe,target,n,weights):
    k=z.shape[1];b=np.log(.5+np.bincount(target,weights=weights,minlength=n));v=np.zeros((k,n))
    eye=np.eye(n)[target]
    for _ in range(120):
        delta=(soft(z@v+b)-eye)*weights[:,None]
        v-=.25*(z.T@delta/len(z)+.1*v)
        b-=.25*delta.mean(0)
    return soft(xe@v+b)[:,n//2:].sum(1)
def balanced(yy):
    c=np.bincount(yy,minlength=2)
    assert c.min()>0
    return .5*len(yy)/c[yy]
def check():
    yy=np.array([0,0,0,1],int)
    np.testing.assert_array_equal(np.bincount(yy,weights=balanced(yy)),[2.,2.])
    a=np.full((3,3,5),10.)
    a[0,0,1]=12;a[0,1,2]=8;a[1,1,1]=12;a[1,0,2]=8;a[2,1,1]=12;a[2,1,2]=8
    np.testing.assert_equal(aux(a),[0,2,1])
    h=soft(np.zeros((1,6)))
    np.testing.assert_allclose(h[:,3:].sum(1),[.5])
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(len(t),1));o=t[[80]]
    a,ok=gather(t,x,o,24);x[81:,:4]*=10
    b,g=gather(t,x,o,24)
    assert ok.all() and g.all()
    np.testing.assert_equal(feature(a),feature(b))
def run(out):
    check(); root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);e=t-tr.DAY
    a,ok=gather(ht,hx,e,24);b,complete=gather(ht,hx,t,24)
    x=feature(a);aux_y=aux(b)
    assert np.all(((b[:,-1,3]>a[:,-1,3])==y)[ok&complete])
    pred={k:q.copy() for k in ("base","cross","balanced_binary","original_aux","original_binary")}
    mo=tr.month(t);adj=np.zeros(len(t),bool)
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        trn=ok&complete&(t<start-20*tr.DAY);ev=ok&(mo==h)
        if trn.sum()<90 or not ev.any():continue
        assert t[trn].max()<e[ev].min()
        adj|=ev
        xx=x[trn];mu=xx.mean(0);sd=np.maximum(1.,xx.std(0));z=(xx-mu)/sd;xe=(x[ev]-mu)/sd
        yy=y[trn].astype(int);aa=aux_y[trn];prev=yy.mean()
        ww=balanced(yy)
        assert abs(ww.mean()-1)<1e-14 and abs(ww@yy/len(yy)-.5)<1e-14
        ones=np.ones(len(yy))
        ts=[("cross",3*yy+aa,6,ww,.5),("balanced_binary",yy,2,ww,.5),
            ("original_aux",3*yy+aa,6,ones,prev),("original_binary",yy,2,ones,prev)]
        for k,r,n,w,center in ts:pred[k][ev]=np.clip(q[ev]+.25*(train(z,xe,r,n,w)-center),0,1)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    old=Path("daily708/a/private_predictions.npz")
    with np.load(old) as oldz:
        for key,val in (("t",t),("y",y),("prior",p),("base",q),("adjustable",adj)):np.testing.assert_equal(oldz[key],val)
        for tag,key in (("original_aux","cross"),("original_binary","binary")):np.testing.assert_allclose(pred[tag],oldz[key],atol=1e-13,rtol=0)
    rec={k:[float(((v>p)==y)[y==b].mean()) for b in (False,True)] for k,v in pred.items()}
    result=dict(original_predictions_sha256=sha256(old.read_bytes()).hexdigest(),recall_nonup_up=rec,protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      auxiliary_clear=int(complete.sum()),auxiliary_distribution=np.bincount(aux_y[complete],minlength=3).tolist(),
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
