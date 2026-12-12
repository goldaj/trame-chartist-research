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
    classes=2*y.astype(int)+amp.astype(int)
    x=encode(t,p,i,v)["additive"]
    assert x.shape[1]==14
    def raw(a,m):
        return np.c_[np.ones(len(a)),(a-m["mean"])/m["norm"]]@m["weights"]
    tar=[]; actual=[]; ds=[]; ms=[]; js=[]
    clipped=ties=0; err=0.0
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),"s").astype(int))
        e=int(np.datetime64(str(yr+1),"s").astype(int))
        tr=target<s-20*DAY;va=(s<=target)&(target<e)
        b=fit(x[tr],y[tr]);prior=b["prior"]
        direct=predict(x[va],b)>prior
        q=np.stack([raw(x[va],fit(x[tr],classes[tr]==k)) for k in range(4)],axis=1)
        this=max(float(np.abs(q.sum(axis=1)-1).max()),
                 float(np.abs(q[:,2:].sum(axis=1)-raw(x[va],b)).max()))
        assert this<1e-12
        err=max(err,this)
        clipped+=int(((q<0)|(q>1)).any(axis=1).sum())
        q=np.clip(q,0,1);q/=q.sum(axis=1,keepdims=True)
        assert np.isfinite(q).all()
        diff=q[:,2:].max(axis=1)/prior-q[:,:2].max(axis=1)/(1-prior)
        ties+=int((diff==0).sum())
        joint=np.where(diff==0,direct,diff>0)
        ds.extend(direct);ms.extend(q[:,2:].sum(axis=1)>prior);js.extend(joint)
        tar.extend(target[va]);actual.extend(y[va])
    t0,y0,d,m,j=map(np.asarray,(tar,actual,ds,ms,js))
    assert len(y0)==1826 and abs(score(y0,d)-.5452056249238236)<1e-12 and t0.max()<END
    mon=t0.astype("datetime64[s]").astype("datetime64[M]")
    ix=[mon==v for v in np.unique(mon)]
    counts=np.array([[(z&y0).sum(),(z&~y0).sum()] for z in ix])
    samples=np.random.default_rng(20261212).integers(len(ix),size=(2000,len(ix)))
    comp={}
    for k,a,b in [("marginal-direct",m,d),("joint-direct",j,d),("marginal-joint",m,j)]:
        delta=(a==y0).astype(int)-(b==y0)
        totals=np.array([[delta[z&y0].sum(),delta[z&~y0].sum()] for z in ix])
        boot=(totals[samples].sum(axis=1)/counts[samples].sum(axis=1)).mean(axis=1)*100
        comp[k]=dict(different=int((a!=b).sum()),repairs=int((delta==1).sum()),
            harms=int((delta==-1).sum()),diff_pp=(score(y0,a)-score(y0,b))*100,
            interval=list(np.quantile(boot,[.025,.975])))
    print(json.dumps(dict(n=len(y0),max_error=err,clipped=clipped,ties=ties,
          ba=dict(TWIN=score(y0,d),marginal=score(y0,m),joint=score(y0,j)),comparisons=comp),indent=2))
if __name__=="__main__":
    run()
