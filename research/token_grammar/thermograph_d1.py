"""Diffuse signed hourly returns on a volume-weighted temporal graph."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="cd95ebe4e8ea97e57e9faa8090173df2b255d75f"
def ranks(v):
    lt=(v[:,:,None]>v[:,None,:]).sum(2)
    eq=(v[:,:,None]==v[:,None,:]).sum(2)
    return (lt+(eq-1)/2)/(v.shape[1]-1)
def pack(s,r):
    n=s.shape[1];i=np.arange(n)
    close=abs(i[:,None]-i[None,:])<=2
    w=close[None,:,:]/(1+4*abs(r[:,:,None]-r[:,None,:]))
    w/=w.sum(2,keepdims=True)
    b=(w@s[:,:,None])[:,:,0];c=(w@b[:,:,None])[:,:,0]
    return np.c_[b[:,-1],c[:,-1],c[:,-4:].mean(1),abs(c-s).mean(1)]
def check():
    check_source();s=np.ones((1,16));r=np.full((1,16),.5)
    np.testing.assert_allclose(pack(s,ranks(np.ones_like(s))),pack(s,r*0))
    r[0,-1]=1
    np.testing.assert_allclose(pack(s,r),[[1,1,1,0]],atol=1e-14)
    s[:,:-1]=-1
    assert pack(s,r)[0,0]>pack(s,r*0)[0,0]
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    s=np.sign(r);u=ranks(v)
    x=pack(s,u);f=pack(s,0*u);w=pack(s,np.roll(u,4,axis=1))
    m=np.c_[s.mean(1),s[:,-1],np.clip(abs(r).mean(1),0,4)/4,np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],rotated=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,z in obs.items(): pred[kn][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      terminal_second_diff_vs_fixed_pct=float(100*(abs(x[adj,1]-f[adj,1])>1e-10).mean()),
      terminal_second_sign_changed_vs_fixed_pct=float(100*(np.sign(np.round(x[adj,1],10))!=np.sign(np.round(f[adj,1],10))).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
