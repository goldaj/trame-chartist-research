"""H1-1020: stale return versus rare return."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit


from research.token_grammar.duomesures_h1_1016 import words,coords,W
PROTOCOL="H1-1020-local-freeze"

def cuts(a):
    last=np.zeros((len(a),3),dtype=int);cnt=last.copy()
    ii=np.arange(len(a));z=np.zeros((len(a),3),dtype=int)
    for k,j in enumerate(a.T+1,1):
        active=(last>0).all(1);m=cnt.min(1)
        old=last.argmin(1);rare=cnt.argmin(1)
        disagree=active&((cnt==m[:,None]).sum(1)==1)&(old!=rare)
        for u,c in enumerate((disagree&(j==old),active&(j==old),disagree&(j==rare))):
            z[(z[:,u]==0)&c,u]=k
        last[ii,j]=k;cnt[ii,j]+=1
    return z
def oracle(w):
    result=[0,0,0]
    for k,j in enumerate(w):
        p=w[:k]
        if len(set(p))<3:continue
        old=min(set(p),key=lambda v:max(i for i,s in enumerate(p) if s==v))
        rare={v for v in set(p) if p.count(v)==min(p.count(s) for s in set(p))}
        different=len(rare)==1 and old not in rare
        for u,b in enumerate((different and j==old,j==old,different and j in rare)):
            if b and not result[u]:result[u]=k+1
    return result
def check():
    from itertools import permutations
    w=np.array(np.unravel_index(np.arange(3**W),[3]*W)).T-1
    z=cuts(w)
    np.testing.assert_equal(z,np.array([oracle(tuple(row)) for row in w]))
    assert np.count_nonzero(z[:,0])>0 and np.any(z[:,0]>z[:,1])
    for p in permutations((-1,0,1)):np.testing.assert_equal(z,cuts(np.array(p)[w+1]))
    for k in range(4,W+1):np.testing.assert_equal(cuts(w[:,:k]),np.where(z<=k,z,0))
def make(t,rows,end):
    a,ok=words(t,rows,end)
    f,r,b=cuts(a).T
    m=np.c_[np.ones(len(a)),np.mean(a<0,1),np.mean(a==0,1),np.mean(a>0,1),np.mean(a[:,1:]!=a[:,:-1],1),a[:,-1]]
    primary=coords(a,f)
    duration=primary.copy();duration[:,1:]=0
    data=dict(front=primary,alt=coords(a,r),rarity=coords(a,b),matched=coords(a,r*(f>0)),duration=duration,simple=np.zeros_like(primary))
    out={}
    for k,v in data.items():
        w=np.zeros((len(end),m.shape[1]+4));w[ok]=np.c_[m,v];out[k]=w
    return out,ok,out["front"][:,-4]>0
def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[ht>=stamp("2013-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-3*tr.H1);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.H1;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()))
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
