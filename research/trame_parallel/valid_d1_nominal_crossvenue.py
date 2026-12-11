from hashlib import sha256
from pathlib import Path
import json,sys
import numpy as np
from research.token_grammar.release_order_running_balance_d1_1161 import make,check,tr,read,gather,fit,summary
from research.token_grammar import release_order_running_balance_d1_1161 as d1
from research.token_grammar.venueglyph_h1 import tape

def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2012-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    x,xv,xm=make(ht,hx,ts-3*tr.DAY)
    X=x["best_only"]
    train=(ts>=stamp("2013-01-01"))&(ts<stamp("2017-01-01")-20*tr.DAY)&oo&xv&xm
    assert train.sum()==348
    a=X[train];mu=a.mean(0);sd=np.maximum(1.,a.std(0));u=(a-mu)/sd
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(yy[train]-yy[train].mean())/len(u))
    dec=lambda z:((z-mu)/sd)@f
    bs=dec(X[ii]); np.testing.assert_array_equal(bs,fit(X,yy,train,ii))
    route=xm[ii]&xv[ii]&oo[ii]
    pred_stamp=q.copy();pred_stamp[route]=np.clip(q[route]+.5*bs[route],0,1)
    replay=summary(t,y,p,{"base":q,"cross":pred_stamp})
    raw=replay["scores"]["cross"]["ba"]
    assert abs(raw-.55639)<.00001
    b,pins,inv=tape(root/"crossvenue02")
    bt=np.array(sorted(b));assert bt.max()<tr.END+1
    bx=np.c_[np.array([b[z] for z in bt]),np.ones(len(bt))]
    v,vok,vm=make(bt,bx,t-3*tr.DAY)
    bx[:,4]=10
    w,wok,wm=make(bt,bx,t-3*tr.DAY)
    assert np.array_equal(v["best_only"],w["best_only"]) and np.array_equal(vm,wm) and np.array_equal(vok,wok)
    common=xv[ii]&vok&oo[ii]&(t>=stamp("2020-01-01"))
    assert 500<common.sum()<=731
    st,bi=route[common],vm[common]
    Z=v["best_only"][common];Q=q[common];s=bs[common];b=dec(Z)
    def use(mask,correction):
        r=Q.copy();r[mask]=np.clip(Q[mask]+.5*correction[mask],0,1);return r
    arms={"base":Q,"stamp":use(st,s),"cross":use(bi,b),"binance_on_stamp_mask":use(st,b),"stamp_on_binance_mask":use(bi,s),
          "both_binance":use(bi&st,b),"only_binance":use(bi&~st,b),"only_stamp":use(st&~bi,s)}
    flags=x["front"][ii[common],-4]!=v["front"][common,-4]
    report=summary(t[common],y[common],p[common],arms)
    counts=dict(stamp=int(st.sum()),binance=int(bi.sum()),both=int((st&bi).sum()),stamp_only=int((st&~bi).sum()),binance_only=int((bi&~st).sum()),different_frontiers=int(flags.sum()),
                both_different_length=int((flags&bi&st).sum()))
    result=dict(common=int(common.sum()),pins=pins,invalid=inv,bitstamp_full_replay=raw,weights_sha256=sha256(np.r_[mu,sd,f].tobytes()).hexdigest(),
        source_sha256=sha256(Path(d1.__file__).read_bytes()).hexdigest(),reference_sha=base,counts=counts,pooled=report)
    out.mkdir(exist_ok=True,parents=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
