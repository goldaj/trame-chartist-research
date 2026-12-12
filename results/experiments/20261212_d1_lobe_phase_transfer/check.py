from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from twin_input import daily,cohort,DAY,END,H,encode,read,fit,predict

def parts(r):
    a=0
    while a<len(r):
        if r[a]==0:
            a+=1
            continue
        sign=1 if r[a]>0 else -1
        b=a+1
        while b<len(r) and sign*r[b]>0:b+=1
        yield sign,r[a:b]
        a=b

def features(p):
    r=np.diff(np.log(p))
    runs=list(parts(r))
    m=[sum(r>0),sum(r<0),sum(r==0),len(runs)]
    def emit(rot):
        old=None; events=[]
        for sign,w in runs:
            if rot:
                v=np.roll(w,-1)
                assert np.array_equal(np.sort(v),np.sort(w))
            else:
                v=w
            phase=np.sign(np.dot(np.abs(v),2*np.arange(len(v))-len(v)+1))
            if old and old[0]*sign==-1 and old[1]*phase==-1:
                events.append(sign);old=None
            else:
                old=sign,phase
        return [len(events),sum(events)]
    return m,emit(False),emit(True)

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
    m,f,g=(np.array(x) for x in zip(*(features(x) for x in p[i])))
    split=len(p)//2
    pp=p.copy();pp[split:]*=np.exp(np.arange(24)*.03)
    for j in i[(i<split)&(i>=split-30)]:assert features(p[j])==features(pp[j])
    b=encode(t,p,i,v)["additive"]
    x={"TWIN":b,"marges":np.c_[b,m],"phase":np.c_[b,m,f],"rotation":np.c_[b,m,g]}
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
    for k in ("TWIN","marges","rotation"):
        d=cr["phase"].astype(int)-cr[k]
        totals=np.array([[d[z&y0].sum(),d[z&~y0].sum()] for z in ix])
        v=(totals[samples].sum(axis=1)/counts[samples].sum(axis=1)).mean(axis=1)*100
        out["phase-"+k]=[100*(out["phase"]["ba"]-out[k]["ba"]),*np.quantile(v,[.025,.975])]
    print(json.dumps(dict(n=len(y0),months=len(ix),activation=int((f[cohort_mask,0]>0).sum()),
                          rotation_active=int((g[cohort_mask,0]>0).sum()),metrics=out),indent=2))
if __name__=="__main__":
    run()
