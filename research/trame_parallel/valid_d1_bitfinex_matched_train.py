"""Matched TRAIN for two daily feeds. Original frozen candidate stays unchanged."""
from pathlib import Path
from hashlib import sha256
import sys,json,numpy as np
from research.trame_parallel.valid_d1_nominal_bitfinex import native,make_daily,make,tr,read,gather,fit,summary,check
PINS={"raw":"5985cd335997af165152a4c6cdb7b2d90c1b81cc8829b83284604502c84eba02","normalized":"239fa4f0b26e3714c31337777aadaabed0bd1264df33fd6ab481177cb7922fd0"}
d=lambda x:int(np.datetime64(x,"s").astype(int))
def train_source():
    root=Path("bitfinex_d1_nominal_train")
    raw=(root/"response.json").read_bytes(); dat=(root/"daily.json").read_bytes()
    assert sha256(raw).hexdigest()==PINS["raw"] and sha256(dat).hexdigest()==PINS["normalized"]
    a=np.asarray(json.loads(dat));t=a[:,0].astype(int)+tr.DAY
    assert (t%tr.DAY==0).all() and (np.diff(t)>0).all() and t.max()<=d("2016-12-12") and len(t)==1345
    return t,a[:,[3,2,1,4,5]]
def decoder(x,y,m):
    A=x[m];mu=A.mean(0);sd=np.maximum(1,A.std(0));u=(A-mu)/sd
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[m]-y[m].mean())/len(u))
    return lambda v:((v-mu)/sd)@f,sha256(np.r_[mu,sd,f].tobytes()).hexdigest()
def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    ht,hx=read("H1",f,tr.H1);ts=ht[(ht>=d("2012-01-01"))&(ht%tr.DAY==0)]
    hist,valid=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yhist=hist[:,-1]>hist[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yhist[ii],y)
    x,xv,xm=make(ht,hx,ts-3*tr.DAY)
    st=x["best_only"]
    train=(ts>=d("2013-01-01"))&(ts<d("2017-01-01")-20*tr.DAY)&valid
    oldmask=train&xv&xm
    assert oldmask.sum()==348
    old,od=decoder(st,yhist,oldmask)
    assert od=="85de87acedaef0b51a8c24137d36463a44ca88e202659a6b55fde8a065790e36"
    u,v=train_source();bf,bv,bm=make_daily(u,v,ts-3*tr.DAY)
    both=train&xv&bv; shared=both&xm&bm
    counts=dict(common=int(both.sum()),common_closures=int(shared.sum()),bitstamp_eligible=int((both&xm).sum()),bitfinex_eligible=int((both&bm).sum()))
    result=dict(counts=counts,pins=PINS,reference_sha=base)
    out.mkdir(exist_ok=True,parents=True)
    if shared.sum()<40:
        result.update(status="insufficient_support")
    else:
        ds,sd=decoder(st,yhist,shared);db,bd=decoder(bf["best_only"],yhist,shared)
        tb,xb=native();bb,bbv,bbm=make_daily(tb,xb,t-3*tr.DAY)
        com=xv[ii]&valid[ii]&bbv&(t>=d("2020-01-01"))
        assert com.sum()==730
        sm=xm[ii][com];bm=bbm[com];e=sm&bm;yy=y[com];ref=q[com]
        X=st[ii][com];Y=bb["best_only"][com]
        def corr(mask,z):
            w=ref.copy();w[mask]=np.clip(ref[mask]+.5*z[mask],0,1);return w
        arms=dict(base=ref,
                  cross=corr(e,db(Y)),stamp_head_on_bitfinex=corr(e,ds(Y)),
                  bitfinex_head_on_stamp=corr(e,db(X)),stamp_head_on_stamp=corr(e,ds(X)),
                  frozen_stamp_head_on_common_bitfinex=corr(e,old(Y)),
                  frozen_transfer_native_mask=corr(bm,old(Y)),
                  matched_train_bitfinex_native_mask=corr(bm,db(Y)))
        j=summary(t[com],yy,p[com],arms)
        result.update(status="fit",pooled=j,test_common=int(com.sum()),test_shared_closures=int(e.sum()),heads=dict(frozen=od,stamp_matched=sd,bitfinex_matched=bd))
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":run(Path(sys.argv[1]))
