"""H1-1018: a predictable letter selects a cut."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit


from research.trame_parallel.valid_letter_recover import check as verify,words,cuts,table,W

PROTOCOL="H1-1018-local-freeze"
def eligible(w):
    f,u,c=cuts(w).T
    i=np.where((f>0)&((c==0)|(f<c)),f,c)
    return f,u,i
def check():
    verify()
    w=np.array(np.unravel_index(np.arange(3**8),[3]*8)).T-1
    r=eligible(w)
    assert (r[2]>0).sum()==5603
    for j in range(4,9):
        np.testing.assert_array_equal(eligible(w[:,:j]),np.where(np.asarray(r)<=j,r,0))
        v=w[:,:j];h=(v+1)@(3**np.arange(j-1,-1,-1))
        hit=table(j,True)[0][h]|table(j,True)[1][h]
        sig=np.c_[(v==-1).sum(1),(v==0).sum(1),(v==1).sum(1),v@np.arange(1,j+1),(v[:,1:]!=v[:,:-1]).sum(1)]
        m={}
        for q,a,z in zip(sig,v[:,2],hit):
            if z:
                s=tuple(q)
                assert m.setdefault(s,a)==a
def make(t,rows,end):
    w,ok=words(t,rows,end)
    f,u,j=eligible(w)
    ix=np.arange(len(w))
    d=(w[:,1:]!=w[:,:-1]).cumsum(1)
    def co(n,mode):
        k=np.maximum(n-1,0);d1=np.maximum(n,1)
        mean=w.cumsum(1)[ix,k]/d1
        z=np.c_[n/W,w[:,2],mean,d[ix,np.maximum(k-1,0)]/d1]
        if mode=="match":z[:,1]=mean
        if mode=="duration":z[:,1:]=0
        return z*(n>0)[:,None]
    front=co(f,'all')
    raw=np.zeros_like(front);raw[:,1]=w[:,2]
    arms=dict(front=front,inclusive=co(j,"all"),no_transitions=co(u,"all"),
              matched=co(f,"match"),duration=co(f,"duration"),raw_letter=raw,simple=np.zeros_like(front))
    base=np.c_[np.ones(len(w)),(w<0).mean(1),(w==0).mean(1),(w>0).mean(1),w@np.arange(1,W+1)/36,
               (w[:,1:]!=w[:,:-1]).mean(1)]
    out={}
    for k,v in arms.items():
        z=np.zeros((len(end),10));z[ok]=np.c_[base,v];out[k]=z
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
        mon=has[ii];counts[name]=int(mon.sum())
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
