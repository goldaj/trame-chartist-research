"""Rank-based coupling of signed returns and activity."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary, read
DAY=tr.DAY
PROTOCOL="17e813a9f31ceae8628ffc480b94afdca092622a"

def rank(z):
    a=z[:,:,None]
    return (np.sum(a>z[:,None,:],axis=2)+.5*np.sum(a==z[:,None,:],axis=2))/z.shape[1]-.5

def desc(r,v):
    a,b,c=rank(r),rank(np.abs(r)),rank(v)
    def cor(x,y):
        d=np.sqrt(np.sum(x*x,axis=1)*np.sum(y*y,axis=1))
        return np.divide(np.sum(x*y,axis=1),d,out=np.zeros(len(r)),where=d>0)
    s=v.sum(1)
    def part(w):
        return np.divide((w*v).sum(1),s,out=np.zeros(len(r)),where=s>0)
    return np.c_[cor(c,a),cor(c,b),part(r>0),part(a>.25)-part(a<-.25)]

def check():
    tr.check()
    q=np.arange(-12,12)[None,:]
    u=q+13
    a,b=desc(q,u),desc(q,u[:,::-1])
    assert np.isclose(a[0,0],1) and np.isclose(b[0,0],-1)
    np.testing.assert_array_equal(desc(q,u),desc(q*3,u*11))
    assert np.all(rank(np.ones((1,24)))==0)

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    h,z=read("H1",folder,3600)
    want=t[:,None]-DAY-3600*np.arange(24,-1,-1)
    ix=np.minimum(np.searchsorted(h,want),len(h)-1)
    ok=(h[ix]==want).all(1)
    q0=z[ix]
    rr=np.round(np.log(q0[:,1:,3]/q0[:,:-1,3]),12)
    vv=q0[:,1:,4]
    perm=np.random.default_rng(264).permuted(vv,axis=1)
    obs=dict(uniform=desc(rr,np.ones_like(vv)),cross=desc(rr,vv),shift=desc(rr,perm))
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        trn=ok&(t<now-20*DAY)
        ev=ok&(m==k)
        if trn.sum()<90 or not ev.any(): continue
        adjust|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,trn,ev)
    assert adjust.any() and all(np.array_equal(z[~adjust],q[~adjust]) for z in pred.values())
    r=dict(protocol=PROTOCOL,ess=float(np.count_nonzero(vv[ok]==0)/vv[ok].size),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adjust.sum()),
           pooled=summary(t,y,p,pred),matched=summary(t[adjust],y[adjust],p[adjust],{k:z[adjust] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adjust,**pred)
    print(json.dumps(r["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    a=p.parse_args()
    run(a.data,a.out)
