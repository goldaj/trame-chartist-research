from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from twin_input import daily,cohort,DAY,END,H,encode,read,fit,predict

def score(y,p):
    return float((p[y].mean()+(~p[~y]).mean())/2)

def run():
    end,a=read("H1",Path("input"),H)
    k=np.searchsorted(end,END)
    end,a=end[:k],a[:k]
    pin=sha256(end.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()
    assert pin=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    t,p=daily(end-H,a[:,3]);tv,v=daily(end-H,a[:,4])
    np.testing.assert_array_equal(t,tv)
    assert (t%DAY==0).all() and p.shape[1]==24
    i=cohort(t);target=t[i+1];y=p[i+1,-1]>p[i,-1]
    assert (target-DAY==t[i]).all() and target.max()<END
    amp=(10000*np.abs(np.log(p[i+1,-1]/p[i,-1])))>=100
    def vol(cl):
        rr=10000*np.r_[0,np.diff(np.log(cl))]
        z=np.log1p(np.sqrt(np.c_[np.convolve(rr*rr,np.ones(7),"full")[:len(t)]/7,
                                np.convolve(rr*rr,np.ones(20),"full")[:len(t)]/20]))
        return z
    cl=p[:,-1];vv=vol(cl)
    pp=cl.copy();j=len(pp)//2;pp[j:]*=2
    assert np.array_equal(vol(pp)[:j],vv[:j])
    valid=i>=27
    nxt=np.maximum(i-27,0)
    valid&=t[i]-t[nxt]==27*DAY
    x={"TWIN-fields":encode(t,p,i,v)["additive"],"RMS":vv[i],"lag7":vv[np.maximum(i-7,0)]}
    yall=[];aall=[];direction=[];tt=[]
    out={k:[] for k in ("prior",*x)}
    dec={k:[] for k in out}
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),"s").astype(int))
        e=int(np.datetime64(str(yr+1),"s").astype(int))
        tr=target<s-20*DAY;va=(s<=target)&(target<e)
        b=fit(x["TWIN-fields"][tr],y[tr])
        direction.extend(predict(x["TWIN-fields"][va],b)>b["prior"])
        at=tr&valid;pri=float(amp[at].mean())
        yall.extend(y[va]);aall.extend(amp[va]);tt.extend(target[va])
        for k in out:
            if k=="prior": v=np.full(va.sum(),pri)
            else:
                model=fit(x[k][at],amp[at]);assert model["prior"]==pri
                v=np.where(valid[va],predict(x[k][va],model),pri)
            out[k].extend(v);dec[k].extend(v>pri)
    y0,a0,d0,t0=map(np.asarray,(yall,aall,direction,tt))
    assert len(y0)==1826 and abs(score(y0,d0)-.5452056249238236)<1e-12
    mon=t0.astype("datetime64[s]").astype("datetime64[M]")
    ix=[mon==v for v in np.unique(mon)]
    samples=np.random.default_rng(20261212).integers(len(ix),size=(2000,len(ix)))
    n=[z.sum() for z in ix]
    res={};loss={}
    for k in out:
        p0=np.asarray(out[k]);h=np.asarray(dec[k])
        loss[k]=(p0-a0)**2
        res[k]=dict(aux_ba=score(a0,h),brier=float(loss[k].mean()),high=int(h.sum()),
            realised_high=float(a0[h].mean()) if h.any() else None,
            realised_low=float(a0[~h].mean()),
            dir_high=score(y0[h],d0[h]) if h.any() else None,dir_low=score(y0[~h],d0[~h]))
    for k in ["prior","lag7"]:
        l=loss["RMS"]-loss[k]
        totals=np.array([l[z].sum() for z in ix])
        boot=totals[samples].sum(axis=1)/np.array(n)[samples].sum(axis=1)
        res["RMS-"+k]=[float(l.mean()),*np.quantile(boot,[.025,.975])]
    print(json.dumps(dict(metrics=res,n=len(a0),exceeds=int(a0.sum())),indent=2))
if __name__=="__main__":
    run()
