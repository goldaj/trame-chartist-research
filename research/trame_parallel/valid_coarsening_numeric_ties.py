"""Numeric tie sensitivity of same-support coarsening; no predictive fit."""
import json,numpy as np
from pathlib import Path
from hashlib import sha256
from research.token_grammar.m1_coarsening_frustration_h1_1306 import pref,tr,read
def replay(r):
    n=len(r);front=np.zeros((n,4))
    s=lambda x:np.where(abs(x)<=1e-12,0,np.sign(x))
    for k in range(6,r.shape[1]+1,2):
        a,b=r[:,:k:2],r[:,1:k:2]
        va=np.sign(s(a+b).sum(1));vb=np.sign(s(r[:,0])+s(r[:,k-1])+s(b[:,:-1]+a[:,1:]).sum(1))
        hit=(va*vb<0)&(front[:,0]==0)
        front[hit]=np.c_[np.ones(n),np.full(n,k/r.shape[1]),va,vb][hit]
    return front
def run():
    f=Path("input");r=Path(".");pins=tr.validate_minute_sources(f,r/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60);out={}
    for name,get,t,x,step,shift,width in [("H1",lambda:tr.hourly(r,54),mt,mx,60,3*tr.H1,180),("D1",lambda:tr.daily_record(r,38),ht,hx,tr.H1,2*tr.DAY,72)]:
        origins,ref=get();o=origins["t"];assert o.max()<tr.END
        counts=dict(n=0,exact_changed=0,telescoping_changed=0,floor_and_telescoping_changed=0,changed_closure_flag=0)
        for i in range(0,len(o),512):
            want=o[i:i+512,None]-shift-step*np.arange(width,-1,-1)
            j=np.minimum(np.searchsorted(t,want),len(t)-1);p=x[j,3]
            v=(t[j]==want).all(1)&(p>0).all(1);log=np.log(p[v])
            agg=np.diff(log).reshape(-1,12,width//12).sum(2)
            tel=np.diff(log[:,::width//12]);raw=pref(agg)[0]
            tol=replay(agg);direct=pref(tel)[0];both=replay(tel)
            counts["n"]+=int(v.sum())
            for key,other in [("exact_changed",tol),("telescoping_changed",direct),("floor_and_telescoping_changed",both)]:
                counts[key]+=int((raw!=other).any(1).sum())
            counts["changed_closure_flag"]+=int((raw[:,0]!=both[:,0]).sum())
        out[name]=dict(counts,ref_sha256=ref)
    return dict(result=out,minute_source_pins=pins,train_fit=False,tie_epsilon=1e-12)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
