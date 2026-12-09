"""D1-800: first same-sign record split in USD versus PAXG."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref, triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
PROTOCOL="cd132da71fdb8e6cf4cbc8a20bf194efea950a1f"

def read_word(u,v,mode):
    n,w=u.shape;a=np.abs(u);b=np.abs(v)
    s=np.sign(np.round(u,12));r=np.sign(np.round(v,12))
    h=np.zeros((n,2));k=h.copy()
    at=np.full((n,2),-1);bt=at.copy()
    rows=np.arange(n); out=np.zeros((n,6))
    cumA=np.maximum(1e-12,a.cumsum(1));cumB=np.maximum(1e-12,b.cumsum(1))
    for j in range(w):
        i=(s[:,j]>0).astype(int);z=(r[:,j]>0).astype(int)
        aa=h[rows,i];bb=k[rows,z]
        p=at[rows,i];q=bt[rows,z]
        x=(s[:,j]!=0)&(a[:,j]>aa+1e-12)
        y=(r[:,j]!=0)&(b[:,j]>bb+1e-12)
        hit=(j>=2)&(out[:,0]==0)&(p>=0)
        if mode=="full":hit&=(s[:,j]==r[:,j])&(p==q)&(x^y)
        elif mode=="usd":hit&=x
        val=np.c_[np.ones(n),np.full(n,(j+1)/12),s[:,j],(j-p)/12,
                  (a[:,j]-aa)/cumA[:,j],(b[:,j]-bb)/cumB[:,j]]
        out[hit]=val[hit]
        h[rows[x],i[x]]=a[x,j];at[rows[x],i[x]]=j
        k[rows[y],z[y]]=b[y,j];bt[rows[y],z[y]]=j
    return out

def check():
    a=np.array([[.02,.01,.03]]);b=np.array([[.02,.01,.015]])
    x=read_word(a,b,"full")
    assert x[0,1]==3/12 and x[0,4]>0>x[0,5]
    assert not read_word(a,a,"full").any()
    assert not read_word(a[:,:2],b[:,:2],"full").any()
    np.testing.assert_array_equal(x,read_word(np.c_[a,[.9]],np.c_[b,[-.3]],"full"))
    np.testing.assert_allclose(x,read_word(4*a,4*b,"full"))

def run(out):
    check();root=Path(".")
    bt,bp,gt,gp,src=ref.build(root)
    assert sha256(tr.files(root/"input","H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    clocks=t[:,None]-2*tr.DAY-np.arange(12,-1,-1)*tr.H1
    u,vu,_=ref.on_grid(clocks,bt,bp,0)
    g,vg,_=ref.on_grid(clocks,gt,gp,0)
    h,vh,_=ref.on_grid(clocks-7*tr.DAY,gt,gp,0)
    good=(vu&vg&vh).all(1)
    x=np.diff(u,axis=1);z=np.diff(u-g,axis=1);w=np.diff(u-h,axis=1)
    a=read_word(x,z,"full")
    desc=dict(cross=a,lagged=read_word(x,w,"full"),usd=read_word(x,x,"usd"),time_only=a.copy())
    desc["time_only"][:,-1]=desc["time_only"][:,-2]
    allmo=tr.month(t);pp={"base":q.copy()};detail={};masks={}
    for k,m in desc.items():
        pred=q.copy()
        ok=(m[:,0]>0)&good
        used=np.zeros(len(t),bool);samples={}
        for mo in np.unique(allmo):
            boundary=int(mo.astype("datetime64[s]").astype(int))-20*tr.DAY
            prior=t<boundary;train=ok&prior
            ev=(allmo==mo)&ok
            if (prior&good).sum()<90 or train.sum()<40 or not ev.any(): continue
            assert t[train].max()<clocks[ev,-1].min()
            used|=ev;samples[str(mo)]=int(train.sum())
            pred[ev]=np.clip(q[ev]+.5*fit(m,y,train,np.flatnonzero(ev)),0,1)
        pp[k]=pred;masks[k]=used
        detail[k]=dict(closures=int(ok.sum()),n=int(used.sum()),month_train=samples,
            median_hours=float(np.median(m[ok,1])*12) if ok.any() else None)
    if masks["cross"].sum()>=40:
        ix=masks["cross"]
        shared=np.logical_and.reduce(list(masks.values()))
        rs=summary(t,y,p,pp)
        matched=summary(t[ix],y[ix],p[ix],{k:v[ix] for k,v in pp.items()})
        shared_res=summary(t[shared],y[shared],p[shared],{k:v[shared] for k,v in pp.items()}) if shared.sum()>=40 else None
    else:rs=matched=shared_res=None
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),reference_sha256=base,
             h1_sha256=tr.SOURCE,eligible=int(good.sum()),detail=detail,pooled=rs,matched_candidate=matched,
             matched_all=shared_res,**src)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=good,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
