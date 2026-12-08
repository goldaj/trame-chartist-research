"""Test causal symbolic recurrence ages in paired candle glyphs."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import check as check_source
PROTOCOL="eceeb9c3128196aa0894b86a89b9e920107c8aa0"
SEED=20261208
N=16

def glyph(a):
    o,h,l,c,v=np.moveaxis(a,-1,0)
    body=np.sign(np.round(np.log(c/o),12)).astype(int)
    wick=np.sign(np.round(np.log(np.minimum(o,c)/l)-np.log(h/np.maximum(o,c)),12)).astype(int)
    return body,wick

def source(t,x,origin):
    wanted=origin[:,None]-np.arange(15,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return (*glyph(x[i]),(t[i]==wanted).all(1))

def ages(b,w):
    g=3*(b+1)+w+1
    last=np.full((len(g),9),-1,dtype=int)
    ix=np.arange(len(g))
    result=np.full(g.shape,16,dtype=int)
    for k in range(g.shape[1]):
        z=last[ix,g[:,k]]
        result[:,k]=np.where(z<0,16,k-z)
        last[ix,g[:,k]]=k
    return result

def token(b,w):
    d=ages(b,w)
    hit=d<16;n=hit.sum(1)
    return np.c_[hit.mean(1),np.where(n>0,(d*hit).sum(1)/np.maximum(1,n),16)/16,
                 d[:,-1]/16,hit[:,-1]],hit

def check():
    check_source()
    b=np.array([[1,1,-1,1]]);w=np.array([[0,1,1,0]])
    np.testing.assert_equal(ages(b,w),[[16,16,16,3]])
    np.testing.assert_equal(ages(b[:,:3],w[:,:3]),ages(b,w)[:,:3])
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f=source(t,x,o);x[56:,:4]*=10
    for v,z in zip(f,source(t,x*2,o)):np.testing.assert_equal(v,z)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);b,w,ok=source(ht,hx,t-tr.H1)
    x,h=token(b,w);f,g=token(b,np.zeros_like(w));z,j=token(b,np.c_[np.zeros(len(w),int),w[:,:-1]])
    m=np.c_[b.mean(1),w.mean(1),b[:,-1],w[:,-1]]
    obs=dict(cross=np.c_[m,x],body_only=np.c_[m,f],lagged=np.c_[m,z],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      recurrence={k:dict(hit_pct=float(100*v[adj].mean()),terminal=float(100*v[adj,-1].mean()))
        for k,v in (("current",h),("body_only",g),("lagged",j))},
      terminal_age_changed_pct=float(100*(x[adj,2]!=f[adj,2]).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
