"""H1-808: a small shape lexicon read across time scales."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref
from research.token_grammar import triscope as tr
from research.token_grammar.venueinvariant_h1_801 import fit
from research.token_grammar.wickchoir import read,summary
PROTOCOL="e163c47f3e27849ced864d1176c2be3c1461af1b"
def lex(z):
    x=np.round(np.diff(z,axis=1),12);s=np.sign(x)
    a,s2=s[:,:-2],s[:,1:-1]
    count=((a==s[:,-2,None])&(s2==s[:,-1,None])).mean(1)
    net=x.sum(1)/np.maximum(1e-14,abs(x).sum(1))
    return np.c_[s[:,-1],count,(s[:,1:]*s[:,:-1]<0).mean(1),net]
def check():
    a=np.tile([0,2],8).tolist()+[0]
    b=np.interp(np.arange(33)/2,np.arange(17),a)
    np.testing.assert_array_equal(lex(np.array(a)[None,:]),lex(b[None,::2]))
    assert np.any(lex(np.array(a)[None,:])!=lex(np.sort(a)[None,:]))
def run_views(t,y,p,q,a,b,c,ok):
    pred={k:q.copy() for k in ("base","cross","native","coarse","shared","shifted")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);dist=[];ntrain=[]
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        ev=ok&(mo==m);train=ok&(t<start-20*tr.H1)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        av,bv,cv=a[train],b[train],c[train]
        mid=(av+bv)*.5;mu=mid.mean(0);sd=np.maximum(1.,mid.std(0))
        av,bv,cv=((v-mu)/sd for v in (av,bv,cv))
        at,bt=(a[ev]-mu)/sd,(b[ev]-mu)/sd
        r=y[train]-q[train];ntrain.append(int(train.sum()))
        h=fit(av,bv,r,True);j=fit(bv,av,r,True)
        dist.append(float(np.linalg.norm(h-j)))
        for k,w,v in (("cross",j,at),("native",h,at),("coarse",j,bt),
                       ("shared",fit(av,bv,r,weight=1),at),("shifted",fit(cv,av,r,True),at)):
            pred[k][ev]=np.clip(q[ev]+.5*(v@w),0,1)
    assert adj.any()
    rer={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()}
    desc=dict(n=int(adj.sum()),training=ntrain,mean_coefficient_distance=float(np.mean(dist)),repairs=rer,
        signature_any_mismatch=int((np.max(abs(a-b),axis=1)[adj]>1e-10).sum()),
        matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}),pooled=summary(t,y,p,pred))
    return desc,adj,pred
def run(out):
    check();root=Path(".")
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);grid=t[:,None]-3*tr.H1-np.arange(32,-1,-1)*tr.H1
    v,ok,_=ref.on_grid(grid,ht,hx[:,3],0);past,old,_=ref.on_grid(grid-24*tr.H1,ht,hx[:,3],0)
    args=(t,y,p,q)
    info,adj,pred=run_views(*args,lex(v[:,-17:]),lex(v[:,::2]),lex(past[:,::2]),(ok&old).all(1))
    bt,bp,gt,gp,src=ref.build(root)
    b,bok,_=ref.on_grid(grid,bt,bp,0);g,gok,_=ref.on_grid(grid,gt,gp,6*tr.H1)
    bo,bi,_=ref.on_grid(grid-24*tr.H1,bt,bp,0);go,gi,_=ref.on_grid(grid-24*tr.H1,gt,gp,6*tr.H1)
    same=(bok&gok&bi&gi).all(1)
    usd,ma,up=run_views(*args,lex(b[:,-17:]),lex(b[:,::2]),lex(bo[:,::2]),same)
    r=b-g;ro=bo-go
    gold,ga,gp=run_views(*args,lex(r[:,-17:]),lex(r[:,::2]),lex(ro[:,::2]),same)
    np.testing.assert_array_equal(ma,ga)
    comparative=summary(t[ga],y[ga],p[ga],{k:v[ga] for k,v in dict(base=q,cross=gp["cross"],usd=up["cross"],gold_native=gp["native"],usd_native=up["native"]).items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=base,native=info,usd=usd,gold=gold,comparative=comparative,**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,gold_adjustable=ga,**pred,
       **{"gold_"+k:v for k,v in gp.items()},**{"usd_"+k:v for k,v in up.items()})
if __name__=="__main__":
    run(Path(sys.argv[1]))
