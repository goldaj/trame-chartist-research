"""Test volume accents that synchronize across independent venues."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_flows import load_flows,window,check as check_source
PROTOCOL="65f527957edd7ccd140ab85108d4ee345a4a3cc2"

def single(v):
    den=np.median(v[:,4:],1)
    return v[:,:4]/np.maximum(den[:,None],1e-14),den>0
def bitstamp(t,x,origin):
    grid=origin[:,None]-np.arange(12)*tr.H1
    i=np.minimum(np.searchsorted(t,grid),len(t)-1)
    return x[i],(t[i]==grid).all(1)
def pack(x,y,s):
    a=x>=1.5;b=y>=1.5
    both=a&b;one=a^b
    return np.c_[both.mean(1),(b&~a).mean(1),(a&~b).mean(1),
                 (s*both).sum(1)/np.maximum(1,both.sum(1)),
                 (s*one).sum(1)/np.maximum(1,one.sum(1)),both[:,0]],both,one
def check():
    check_source()
    x=np.array([[2.,2.,1.,1.]]);y=np.array([[2.,1.,2.,1.]])
    z,b,o=pack(x,y,np.ones_like(x))
    np.testing.assert_equal(b,[[True,False,False,False]])
    np.testing.assert_equal(o,[[False,True,True,False]])
    r=np.c_[x,y,x]
    np.testing.assert_equal(single(r)[0],single(r*11)[0])
    t=np.arange(80)*tr.H1;a=np.ones((80,5))
    g=t[[72]];z,_=bitstamp(t,a,g);a[73:]*=30
    np.testing.assert_equal(z,bitstamp(t,a,g)[0])

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    tape,src,bad=load_flows(Path("crossvenue02"));o=t-2*tr.H1
    x,a=window(o,tape,12);old,b=window(o-tr.H1,tape,12)
    ht,hx=read("H1",folder,tr.H1);z,c=bitstamp(ht,hx,o)
    v,d=single(z[:,:,4]);w,e=single(x[:,:,0]);u,f=single(old[:,:,0])
    ss=np.sign(np.round(np.log(z[:,:4,3]/z[:,:4,0]),12))
    h,hh,j=pack(v,w,ss);ho,hho,jo=pack(v,u,ss)
    def rel(v):return np.clip(np.log(np.maximum(v,1e-14)),-2,2).mean(1)/2
    m=np.c_[rel(v),rel(w),ss.mean(1),x[:,:4,3].mean(1)]
    ok=a&b&c&d&e&f
    obs=dict(cross=np.c_[m,h],lagged=np.c_[m,ho],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for k,f in obs.items(): pred[k][ev]=tr.fit(f,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_archive_sha256=src,binance_bad_rows=bad,
      accent_pct={k:float(100*v[adj].mean()) for k,v in
                 (("current_common",hh),("lagged_common",hho),("current_unilateral",j),("lagged_unilateral",jo))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
