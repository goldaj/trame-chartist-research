"""Inherit a cut phase from a fixed, fully elapsed earlier day."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.ethpunct_d1 import gather
from research.token_grammar.wickchoir import read,summary
PROTOCOL="61d5240b7371b86c7f3c8a31041fc194660aa550"
def efficiency(x):
    return x.sum(1)/np.maximum(abs(x).sum(1),1e-14)
def token(v,phase):
    out=np.zeros((len(v),4))
    for k in range(4):
        select=phase==k;x=v[select]
        cut=[0]+list(range(k or 4,24,4))+[24]
        parts=[x[:,i:j] for i,j in zip(cut,cut[1:])]
        np.testing.assert_equal(np.concatenate(parts,axis=1),x)
        g=np.column_stack([efficiency(p) for p in parts])
        out[select]=np.c_[g.mean(1),g[:,-1],(g[:,:-1]*g[:,1:]<0).mean(1),np.full(len(x),parts[-1].shape[1]/4)]
    return out
def encode(y):
    u,v,w=y[:,:24],y[:,24:48],y[:,48:]
    a,b=abs(v).argmax(1)%4,abs(u).argmax(1)%4
    m=np.c_[np.sign(w.sum(1)),efficiency(w),np.sign(w[:,-1]),np.eye(4)[a]]
    return m,token(w,a),token(w,b),token(w,np.zeros(len(w),int)),a,b
def check():
    x=np.tile(np.r_[np.zeros(48),[1,-1]*12],(2,1))
    x[0,24]=3;x[1,25]=3
    a,b,c,d,p,q=encode(x);assert b[0,-1]==1 and b[1,-1]==.75 and p.tolist()==[0,1]
    t=np.arange(100)*tr.H1;x=np.arange(100,dtype=float);o=t[[90]]-2*tr.H1
    f,k=gather(t,x,o,72);x[89:]*=30;v,h=gather(t,x,o,72)
    assert h.all() and k.all();np.testing.assert_equal(encode(f),encode(v))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=gather(ht,hx,t-tr.DAY-2*tr.H1,72)
    body=np.round(np.log(np.maximum(x[:,:,3],1e-14)/np.maximum(x[:,:,0],1e-14)),12)
    m,f,r,s,a,b=encode(body)
    obs=dict(cross=np.c_[m,f],lag=np.c_[m,r],fixed=np.c_[m,s],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);te=ok&(mo==month)
        if train.sum()<90 or not te.any(): continue
        adj|=te
        for kn,v in obs.items(): pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      phase_counts=np.bincount(a[adj],minlength=4).tolist(),phase_diff_lag=int((a[adj]!=b[adj]).sum()),
      changed_vs_fixed=int(((pred["cross"]>p)!=(pred["fixed"]>p)).sum()),
      changed_vs_lag=int(((pred["cross"]>p)!=(pred["lag"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
