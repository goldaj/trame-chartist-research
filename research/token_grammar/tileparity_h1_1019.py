"""H1-1019: opposite tile-count parity."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit


from research.token_grammar.duomesures_h1_1016 import words,coords,W
PROTOCOL="H1-1019-local-freeze"

def cuts(a):
    s=np.zeros((len(a),a.shape[1]+1),dtype=np.int8);q=s.copy()
    s[:,0]=1;q[:,0]=1
    r=np.zeros((len(a),2),dtype=int)
    diverse=np.zeros(len(a),bool)
    for k in range(1,a.shape[1]+1):
        for j in (2,3):
            if k>=j:
                hit=a[:,k-j]==a[:,k-1]
                v=s[:,k-j]
                s[:,k]|=hit*(((v&1)<<1)|((v&2)>>1))
                q[:,k]+=hit*q[:,k-j]
        q[:,k]=np.minimum(q[:,k],2)
        diverse|=a[:,k-1]!=a[:,0]
        if k>=4:
            for j,c in enumerate((s[:,k]==3,q[:,k]>=2)):
                r[(r[:,j]==0)&diverse&c,j]=k
    return r
def oracle(w):
    from functools import lru_cache
    @lru_cache(None)
    def parse(k):
        if k==0:return [0]
        return [v+1 for d in (2,3) if k>=d and w[k-d:k]==w[k-d:k][::-1] for v in parse(k-d)]
    r=[0,0]
    for k in range(4,len(w)+1):
        if len(set(w[:k]))<2:continue
        p=parse(k)
        if not r[0] and len(set(x%2 for x in p))==2:r[0]=k
        if not r[1] and len(p)>1:r[1]=k
    return r
def check():
    w=np.array(np.unravel_index(np.arange(3**W),[3]*W)).T-1
    r=cuts(w)
    assert tuple((r>0).sum(0))==(294,1074)
    np.testing.assert_equal(r,np.array([oracle(tuple(row)) for row in w]))
    np.testing.assert_equal(r,cuts(-w))
    for k in range(4,W+1):
        np.testing.assert_equal(cuts(w[:,:k]),np.where(r<=k,r,0))
def make(t,rows,end):
    a,ok=words(t,rows,end)
    f,r=cuts(a).T
    m=np.c_[np.ones(len(a)),np.mean(a<0,1),np.mean(a==0,1),np.mean(a>0,1),np.mean(a[:,1:]!=a[:,:-1],1),a[:,-1]]
    primary=coords(a,f)
    duration=primary.copy();duration[:,1:]=0
    data=dict(front=primary,alt=coords(a,r),matched=coords(a,r*(f>0)),duration=duration,simple=np.zeros_like(primary))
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
