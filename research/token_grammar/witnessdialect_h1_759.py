"""H1-759: local causal translation of a shortest witness length."""
from hashlib import sha256
import json
from research.token_grammar.venuestretch_h1_738 import tape
from research.token_grammar.minwitness_h1_753 import certificate,check as check_base
from research.s3r_exotic.binance_flows import window
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="3dcea988acf78ba8a050637d4098db1cf72a19db"
def fields(x):
    g,_,_,n,_=certificate(word(x))
    return np.c_[g,n/16],g[:,:2],n
def cdf(n,s,train):
    base=np.bincount(n[train]-1,minlength=16);base=base/base.sum()
    g=(s[:,0].astype(int)+1)*3+s[:,1].astype(int)+1
    c=np.bincount(g[train]*16+n[train]-1,minlength=144).reshape(9,16)
    c=c+32*base
    c=c/c.sum(1,keepdims=True)
    mid=lambda p:np.cumsum(p,axis=-1)-.5*p
    return mid(base),mid(c)
def apply_len(x,n,s,c):
    z=x.copy()
    g=(s[:,0].astype(int)+1)*3+s[:,1].astype(int)+1
    z[:,-1]=c[n-1] if c.ndim==1 else c[g,n-1]
    return z
def check():
    check_base()
    rng=np.random.default_rng(756);x=np.empty((2,16,4));x[:,:,0]=rng.normal(size=(2,16));x[:,:,3]=x[:,:,0]+.15
    x[:,:,1]=x[:,:,3]+.25;x[:,:,2]=x[:,:,0]-.1
    np.testing.assert_equal(fields(x)[0],fields(x+np.log(17))[0])
    n=np.array([1,1,2,2,3]);s=np.zeros((5,2));tr=np.arange(4)
    a,u=cdf(n,s,tr);b,v=cdf(n+5,s,tr)
    np.testing.assert_equal(u[4,n[:4]-1],v[4,n[:4]+4])
    nn=n.copy();nn[-1]=16;np.testing.assert_equal(cdf(nn,s,tr)[1],u)
def transport(a,b,q,y,train,ev):
    v=np.where(ev[:,None],b,a)
    assert not np.any(train&ev)
    return tr.fit(v,q,y,train,ev)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,st=source(ht,hx,end);tp,pins,invalid=tape(Path("crossvenue02"));v,bn=window(end,tp,16)
    ok=st&bn
    stx,stcode,stn=fields(x);bnx,bncode,bnn=fields(np.log(np.where(bn[:,None,None],v[:,::-1,:],1.)))
    pred={k:q.copy() for k in ("base","cross","raw","unconditional","same_cdf","constant")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);mean_diff=np.zeros(2)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True
        adj|=ev
        maps,ss=cdf(stn,stcode,hist);mapb,bb=cdf(bnn,bncode,hist)
        stc=apply_len(stx,stn,stcode,ss);bc=apply_len(bnx,bnn,bncode,bb)
        mean_diff+=np.array([abs(stc[ev,-1]-bc[ev,-1]).sum(),abs(stx[ev,-1]-bnx[ev,-1]).sum()])
        fs=dict(cross=(stc,bc),raw=(stx,bnx),
            unconditional=(apply_len(stx,stn,stcode,maps),apply_len(bnx,bnn,bncode,mapb)),
            same_cdf=(stc,apply_len(bnx,bnn,bncode,ss)),
            constant=(stx[:,:6],bnx[:,:6]))
        for kn,(a,b) in fs.items():pred[kn][ev]=transport(a,b,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,binance_pins=pins,binance_invalid_rows=invalid,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      mean_abs_difference=(mean_diff/adj.sum()).tolist(),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))



