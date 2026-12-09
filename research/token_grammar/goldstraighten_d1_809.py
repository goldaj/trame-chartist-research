"""D1-809: first efficiency rank swap with constant consensus direction."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref, triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
PROTOCOL="35339110488b92642dd3eb4d379b6f5cf494d8df"

def sliding(x):
    z=np.lib.stride_tricks.sliding_window_view(x,3,axis=1)
    net=z.sum(2);path=abs(z).sum(2)
    return np.divide(abs(net),path,out=np.zeros_like(net),where=path>1e-12),np.sign(np.round(net,12))


def read_word(u,v,mode):
    a,s=sliding(u);b,t=sliding(v)
    n,w=a.shape
    out=np.zeros((n,7))
    d=a-b
    for j in range(1,w):
        good=(out[:,0]==0)&(s[:,j]*s[:,j-1]>0)
        if mode=="full":
            good&=(s[:,j]==t[:,j])&(s[:,j-1]==t[:,j-1])&(d[:,j]*d[:,j-1]<0)&(abs(d[:,j])>1e-12)&(abs(d[:,j-1])>1e-12)
            prior=d[:,j-1];now=d[:,j];secondary=b[:,j]
        else:
            now=a[:,j]-a[:,j-1];good&=abs(now)>=.1
            prior=np.zeros(n);secondary=np.zeros(n)
        word=np.c_[np.ones(n),np.full(n,(j+3)/12),s[:,j],prior,now,a[:,j],secondary]
        out[good]=word[good]
    return out


def check():
    a=np.array([[2.,1.,2.,-2.]])
    b=np.array([[-1.,2.,2.,0.]])
    z=read_word(a,b,"full")
    assert z[0,1]==4/12 and z[0,2]==1 and z[0,3]>0>z[0,4]
    assert not read_word(a,a,"full").any()
    assert not read_word(a[:,:3],b[:,:3],"full").any()
    np.testing.assert_array_equal(z,read_word(np.c_[a,[40]],np.c_[b,[-3]],"full"))
    np.testing.assert_allclose(z,read_word(4*a,4*b,"full"))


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
    desc["time_only"][:,[3,4,6]]=0.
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
