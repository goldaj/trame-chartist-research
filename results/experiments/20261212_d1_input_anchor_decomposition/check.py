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
    def smooth(p):
        r=p.copy()
        med=np.median(p[:,-3:],axis=1)
        r[:,-1]=med
        assert np.array_equal(r[:,:-1],p[:,:-1])
        return r,10000*np.log(p[:,-1]/med)
    assert (t[i]-t[i-1]==DAY).all()
    r,g=smooth(p)
    split=len(p)//2
    pp=p.copy();pp[split:]*=np.exp(np.arange(24)*.03)
    rr,gg=smooth(pp)
    assert np.array_equal(r[:split],rr[:split]) and np.array_equal(g[:split],gg[:split])
    b=encode(t,p,i,v)["additive"]
    rb=encode(t,r,i,v)["additive"]
    for ix in [int(i[(i<split)&(i>=split-30)][-1])]:
        np.testing.assert_array_equal(encode(t,r,np.array([ix]),v)["additive"],
                                      encode(t,rr,np.array([ix]),v)["additive"])
    x={"TWIN":b,"R":rb,"G":np.c_[rb,g[i]],"D":np.c_[rb,g[i-1]]}
    rng=np.random.default_rng(20261212);out={}; predictions={};probs={}
    cohort_mask=(target>=1483228800)
    y0=y[cohort_mask];t0=target[cohort_mask]
    assert len(y0)==1826
    for name,xx in x.items():
        h=[];q=[]
        for yr in range(2017,2022):
            s=int(np.datetime64(str(yr),"s").astype(int))
            e=int(np.datetime64(str(yr+1),"s").astype(int))
            tr=target<s-20*DAY;va=(s<=target)&(target<e)
            mod=fit(xx[tr],y[tr]);pr=predict(xx[va],mod)
            h.extend(pr>mod["prior"]);q.extend(pr)
        predictions[name]=np.array(h);probs[name]=np.array(q)
    orig=predictions["TWIN"];assert abs(score(y0,orig)-.5452056249238236)<1e-12
    cr={k:v==y0 for k,v in predictions.items()}
    for k,v in predictions.items():
        out[k]=dict(ba=score(y0,v),brier=float(np.mean((probs[k]-y0)**2)),
                    fixes=int((~cr["TWIN"]&cr[k]).sum()),harms=int((cr["TWIN"]&~cr[k]).sum()))
    mon=t0.astype("datetime64[s]").astype("datetime64[M]")
    ix=[mon==v for v in np.unique(mon)]
    counts=np.array([[(z&y0).sum(),(z&~y0).sum()] for z in ix])
    samples=rng.integers(len(ix),size=(2000,len(ix)))
    for u,k in (("R","TWIN"),("G","R"),("G","D"),("G","TWIN")):
        d=cr[u].astype(int)-cr[k]
        totals=np.array([[d[z&y0].sum(),d[z&~y0].sum()] for z in ix])
        v=(totals[samples].sum(axis=1)/counts[samples].sum(axis=1)).mean(axis=1)*100
        out[u+"-"+k]=[100*(out[u]["ba"]-out[k]["ba"]),*np.quantile(v,[.025,.975])]
    print(json.dumps(dict(n=len(y0),months=len(ix),different_marks=int((g[i[cohort_mask]]!=0).sum()),metrics=out),indent=2))
if __name__=="__main__":
    run()
