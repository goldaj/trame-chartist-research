"""Read two interleaved streams in each closed four-hour clause."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import gather,check as check_source
PROTOCOL="10ce43fb3831de59df3d86fa9588dc0de93a3d78"
SEED=20261208
N=16

def token(r,interlace):
    blocks=r[:,:r.shape[1]//4*4].reshape(len(r),-1,4)
    if blocks.shape[1]==0:
        return np.empty((len(r),0)),np.empty((len(r),0,2))
    if interlace:
        a=blocks[...,0]+blocks[...,2];b=blocks[...,1]+blocks[...,3]
    else:
        a=blocks[...,0]+blocks[...,1];b=blocks[...,2]+blocks[...,3]
    pos=(a>0)&(b>0);neg=(a<0)&(b<0);opp=(a*b<0)
    den=abs(a)+abs(b)
    gap=np.divide(abs(b)-abs(a),den,out=np.zeros_like(a),where=den>0)
    return (np.c_[pos.mean(1),neg.mean(1),opp.mean(1),pos[:,-1],neg[:,-1],
                opp[:,-1],gap.mean(1),gap[:,-1]],np.stack([np.sign(a),np.sign(b)],2))

def check():
    check_source()
    a=np.array([[4.,4.,-3.,-3.,-4.,-4.,3.,3.]])
    m=a[:,[0,2,1,3,4,6,5,7]]
    np.testing.assert_equal(np.sort(a),np.sort(m))
    u,s=token(a,True);v,h=token(a,False)
    assert u[0,0]==u[0,1]==.5 and v[0,2]==1
    np.testing.assert_equal(token(m,True)[0],v)
    np.testing.assert_allclose(token(8*a,True)[0],u)
    np.testing.assert_equal(token(a[:,:7],True)[0],token(a[:,:4],True)[0])
    assert token(a[:,:3],True)[1].shape[1]==0

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,ok=gather(ht,hx,t-tr.H1)
    ix=np.r_[np.random.default_rng(SEED).permutation(15),15]
    x,s=token(r,True);f,h=token(r,False);w,j=token(r[:,ix],True)
    den=np.maximum(np.median(abs(r),1),1e-14)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1)/den,0,4)/4]
    obs=dict(cross=np.c_[m,x],contiguous=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      clauses={k:dict(opposed_pct=float(100*v[adj,2].mean()),terminal_opposed_pct=float(100*v[adj,5].mean()))
        for k,v in (("current",x),("contiguous",f),("shuffled",w))},
      terminal_sign_pattern_difference_pct=float(100*(s[adj,-1]!=h[adj,-1]).any(1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
