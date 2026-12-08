"""Calendar placebo: a predeclared clock changes grammar boundaries, not labels."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.ethpunct_d1 import gather
from research.token_grammar.phaseinherit_d1 import token,efficiency
from research.token_grammar.wickchoir import read,summary
PROTOCOL="5a659a19a34d354b92c4b4d97efada87d1fe0f54"
EPOCH=int(np.datetime64("2000-01-01","s").astype(int))
def phase(t,period):
    f=np.mod((t-EPOCH)/(tr.DAY*period),1.)
    a=f*(2*np.pi)
    return (4*f).astype(int),np.c_[np.sin(a),np.cos(a)]
def check():
    o=np.arange(100)*tr.DAY+EPOCH
    x=np.arange(100,dtype=float);_,clock=phase(o,29.53)
    a=np.arange(100)<80; q=np.full(100,.53);y=np.arange(100)%2
    W=np.array([[0,1.],[-1.,0.]])
    p=tr.fit(clock,q,y,a,~a);f=tr.fit(clock@W,q,y,a,~a)
    np.testing.assert_allclose(f,p,rtol=0,atol=1e-14)
    b=np.tile([1,-1]*12,(2,1)); f=token(b,np.array([0,2]))
    assert f[0,-1]==1 and f[1,-1]==.5
    t=np.arange(100)*tr.H1;x=np.arange(100,dtype=float);o=t[[90]]-2*tr.H1
    f,k=gather(t,x,o,24);x[89:]*=30;v,h=gather(t,x,o,24)
    assert h.all() and k.all();np.testing.assert_equal(f,v)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1;x,ok=gather(ht,hx,end,24)
    w=np.round(np.log(np.maximum(x[:,:,3],1e-14)/np.maximum(x[:,:,0],1e-14)),12)
    ff=np.sign(w.sum(1));m=np.c_[ff,efficiency(w),np.sign(w[:,-1])]
    a,c=phase(end-24*tr.H1,29.53);b,d=phase(end-24*tr.H1,27);e,f=phase(end-24*tr.H1,31)
    z=token(w,a);r=token(w,np.zeros(len(w),int))
    alt27=token(w,b);alt31=token(w,e)
    obs=dict(cross=np.c_[m,c,z],fixed=np.c_[m,c,r],p27=np.c_[m,d,alt27],p31=np.c_[m,f,alt31],
      clock=np.c_[m,c],clockrot=np.c_[m,-c[:,1],c[:,0]],price=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);te=ok&(mo==month)
        if train.sum()<90 or not te.any(): continue
        adj|=te
        for kn,v in obs.items(): pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    np.testing.assert_allclose(pred["clock"],pred["clockrot"],rtol=0,atol=1e-14)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      phase_counts=np.bincount(a[adj],minlength=4).tolist(),different_words_vs_fixed=int((z[adj]!=r[adj]).any(1).sum()),
      changed_vs_fixed=int(((pred["cross"]>p)!=(pred["fixed"]>p)).sum()),
      clock_alias_max_diff=float(abs(pred["clock"]-pred["clockrot"]).max()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
