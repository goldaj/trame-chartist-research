"""World-token pilot: cross-venue relations at one auditable clock."""
import json,sys,numpy as np
from pathlib import Path
from hashlib import sha256
from research.trame_parallel.valid_d1_nominal_bitfinex import native,make_daily,make,tr,read,gather,fit,summary,check
from research.trame_parallel.valid_d1_bitfinex_matched_train import train_source
d=lambda x:int(np.datetime64(x,"s").astype(int))
def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    ht,hx=read("H1",f,tr.H1);ts=ht[(ht>=d("2012-01-01"))&(ht%tr.DAY==0)]
    hist,valid=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yhist=hist[:,-1]>hist[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yhist[ii],y)
    x,xv,xm=make(ht,hx,ts-3*tr.DAY)
    ub,vb=train_source();ue,ve=native()
    u=np.r_[ub,ue];v=np.r_[vb,ve];assert (np.diff(u)>0).all() and u.max()<tr.END
    f,fv,fm=make_daily(u,v,ts-3*tr.DAY)
    g,gv,gm=make_daily(u,v,ts-4*tr.DAY)
    eligibility=xv&fv&gv&valid
    train=(ts>=d("2013-01-01"))&(ts<d("2017-01-01")-20*tr.DAY)&eligibility
    common=eligibility[ii]&(t>=d("2020-01-01"))
    assert train.sum()>1000 and 500<common.sum()<=730
    ev=ii[common];QT=q[common];forecasts=dict(base=QT)
    A=x["best_only"];B=f["best_only"];C=g["best_only"]
    AB=np.c_[A,B]
    # Separate selection of actual interaction from linear reparameterization.
    AB_ortho=np.c_[A+B,A-B]/np.sqrt(2)
    ext=lambda a,b,m,n: np.c_[a,b,a*b,np.abs(a-b),m,n,m&n,m^n]
    fields=dict(stamp=A,bitfinex=B,concat=AB,orthogonal=AB_ortho,dup=np.c_[A,A]/np.sqrt(2),
      tied_masks=np.c_[A,xm,fm,xm&fm,xm^fm],cross=ext(A,B,xm,fm),lag_placebo=ext(A,C,xm,gm))
    shape={}; histc={}
    for k,z in fields.items():
        w=fit(z,yhist,train,ev)
        forecasts[k]=np.clip(QT+.5*w,0,1)
        shape[k]=z.shape[1];histc[k]=float(np.max(z[train].std(0)))
    q=summary(t[common],y[common],p[common],forecasts)
    r=dict(common=int(common.sum()),train=int(train.sum()),shape=shape,max_train_sd=histc,
      linear_rotation_max=float(np.max(np.abs(forecasts["concat"]-forecasts["orthogonal"]))),
      dup_max=float(np.max(np.abs(forecasts["stamp"]-forecasts["dup"]))),
      active_stamp=int(xm[ev].sum()),active_bitfinex=int(fm[ev].sum()),active_both=int((xm[ev]&fm[ev]).sum()),pooled=q)
    out.mkdir(exist_ok=True,parents=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":run(Path(sys.argv[1]))
