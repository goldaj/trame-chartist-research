"""D1-811: first asymmetric sign alignment at a one-hour lead."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref, triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
PROTOCOL="260c2c0e0d0a4fd95d73b7c1d57194c64006b924"

from research.s3r_exotic.ethphase_source import MONTHS,load_month
from research.token_grammar.wickchoir import read

def read_word(u,v,mode):
    a=np.sign(np.round(u,12));b=np.sign(np.round(v,12))
    n,w=a.shape;res=np.zeros((n,8))
    for j in range(4,w):
        x=a[:,j-4:j+1];y=b[:,j-4:j+1]
        l=(x[:,:4]==y[:,1:]).sum(1)
        r=(x[:,1:]==y[:,:4]).sum(1)
        s=(x[:,1:]==y[:,1:]).sum(1)
        good=(res[:,0]==0)&(x!=0).all(1)&(y!=0).all(1)
        if mode=="lead":
            word=x[:,:4];good&=(l==4)&(s<=2)&(r<=2)
            v1=s;v2=r
        elif mode=="reverse":
            word=y[:,:4];good&=(r==4)&(s<=2)&(l<=2)
            v1=s;v2=l
        else:
            word=x[:,1:];good&=(s==4)&(l<=2)&(r<=2)
            v1=l;v2=r
        f=(word>0).mean(1)
        good&=(f>0)&(f<1)
        left=u[:,j-4:j+1];right=v[:,j-4:j+1]
        z=np.c_[np.ones(n),np.full(n,(j+1)/24),word[:,-1],f,v1/4,v2/4,
                left.sum(1)/np.maximum(abs(left).sum(1),1e-12),right.sum(1)/np.maximum(abs(right).sum(1),1e-12)]
        res[good]=z[good]
    return res


def check():
    a=np.array([[-1,-1,-1,1,-1.]])
    b=np.array([[1,-1,-1,-1,1.]])
    z=read_word(a,b,"lead")
    assert z[0,1]==5/24 and z[0,2]==1
    assert not read_word(a,b,"reverse").any()
    assert read_word(b,a,"reverse")[0,1]==5/24
    assert not read_word(a,b,"same").any()
    np.testing.assert_array_equal(z,read_word(np.c_[a,[3]],np.c_[b,[-3]],"lead"))


def run(out):
    check();root=Path(".")
    book={}
    pins=json.loads((root/"research/s3r_exotic/ethphase_pins.json").read_text())
    for m in MONTHS:
        info,v=load_month(root/"ethphase_sources",m,False)
        assert info["sha256"]==pins[m] and not (v.keys()&book.keys())
        book.update(v)
    gt=np.array(sorted(book));gp=np.array([book[k] for k in gt])
    assert gt.max()<=tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,dat=read("H1",f,tr.H1);keep=dat[:,4]>0
    bt=ts[keep];bp=dat[keep,3]
    src=dict(pins=pins,eth_positive_hours=len(gt))
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    clocks=t[:,None]-2*tr.DAY-np.arange(24,-1,-1)*tr.H1
    u,vu,_=ref.on_grid(clocks,bt,bp,0)
    g,vg,_=ref.on_grid(clocks,gt,gp,0)
    h,vh,_=ref.on_grid(clocks-tr.DAY,gt,gp,0)
    good=(vu&vg&vh).all(1)
    x=np.diff(u,axis=1);z=np.diff(g,axis=1);w=np.diff(h,axis=1)
    desc=dict(cross=read_word(z,x,"lead"),lagged=read_word(w,x,"lead"),reverse=read_word(z,x,"reverse"),same=read_word(z,x,"same"))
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
            median_hours=float(np.median(m[ok,1])*24) if ok.any() else None)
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
