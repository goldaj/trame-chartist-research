"""Fixed D1-854 grammar, factorized correction for the frozen reference."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.palirun_d1_854 import forms,fit,tr,summary,read

def orth(x,q,train):
    v=np.c_[np.ones(len(q)),q]
    return x-v@np.linalg.lstsq(v[train],x[train],rcond=None)[0]

def check():
    q=np.arange(12.)/12;x=np.c_[2-3*q,1+7*q]
    train=np.arange(len(q))<8
    a=orth(x,q,train);assert abs(a).max()<1e-12
    x[-1]*=17
    np.testing.assert_array_equal(a[:-1],orth(x,q,train)[:-1])

def run():
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38)
    t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);a,ok=forms(ht,hx,t-2*tr.DAY)
    x=a["full"];active=ok&(x[:,0]>0)
    split=int(np.datetime64("2020-01-01","s").astype(int))
    train=(t<split-20*tr.DAY)&active
    ev=t>=split;live=ev&active
    assert train.sum()>350 and ev.sum()==731 and live.sum()>350
    adj=orth(x,q,train)
    pp={"base":q.copy()}
    for tag,f0 in (("normal",x),("orth",adj)):
        for mode,yy in (("raw",y),("resid",y-q)):
            k="cross" if tag=="orth" and mode=="resid" else f"{tag}_{mode}"
            pp[k]=q.copy();pp[k][live]=np.clip(q[live]+.5*fit(f0,yy,train,np.flatnonzero(live)),0,1)
    out={"n_train":int(train.sum()),"n_evaluated_active":int(live.sum()),"reference_sha256":base,"input_sha256":tr.SOURCE,
         "summary":summary(t[ev],y[ev],p[ev],{k:v[ev] for k,v in pp.items()})}
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=="__main__":run()
