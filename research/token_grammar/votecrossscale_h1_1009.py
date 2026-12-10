"""H1-1009: five ballots over scales."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="H1-1009-local-freeze"
W=7

from itertools import combinations
def ballot(u):
    v=np.log(u)
    q=np.stack([np.rint((v[:,6:]-v[:,6-k:-k])*100000).astype(np.int64) for k in (1,3,6)],2)
    q=q*q*np.array([6,2,1])
    s=np.sign(q-q[:,:,[1,2,0]])
    win=q.argmax(2)
    return s,win
def cyc(s):
    v=s.sum(1)
    return (s!=0).all((1,2))&((v>0).all(1)|(v<0).all(1))
def bounds(s,win):
    z=np.zeros((len(s),4),dtype=int)
    for k in range(5,s.shape[1]+1):
        a=s[:,k-5:k]
        complete=(a!=0).all((1,2))
        tri=np.zeros(len(a),bool)
        for ii in combinations(range(5),3):tri|=cyc(a[:,ii])
        leaders=win[:,k-5:k]
        multi=np.stack([(leaders==j).any(1) for j in range(3)],axis=1).all(1)
        for j,q in enumerate((cyc(a),tri,cyc(a[:,-3:]),multi)):
            z[(z[:,j]==0)&q&complete,j]=k
    return z
def check():
    a=np.array([[[1,1,-1],[-1,1,1],[1,-1,1],[1,1,-1],[-1,-1,1],[0,0,0],[1,1,-1]]])
    z=bounds(a,np.array([[0,1,2,0,2,0,0]]))
    assert z[0,0]==5 and bounds(a[:,:5],np.array([[0,1,2,0,2]]))[0,0]==5
    assert not cyc(np.zeros((1,5,3))).any()
def make(t,rows,end):
    grid=end[:,None]-tr.H1*np.arange(W+5,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,3]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all(1)&(p>0).all(1)
    s,w=ballot(p[ok]);f,r,b,h=bounds(s,w).T
    m=np.c_[np.ones(len(s)),(s==0).any(2).mean(1),s.mean(1),(w==0).mean(1)]
    def co(n):
        i=np.arange(len(s));k=np.maximum(n-1,0);d=np.maximum(n,1)
        return np.c_[n/W,s.cumsum(1)[i,k,:]/d[:,None]]*(n>0)[:,None]
    dur=co(f);dur[:,1:]=0
    data=dict(front=co(f),triplet=co(r),last_three=co(b),diversity=co(h),duration=dur,simple=np.zeros_like(dur))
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
    support={name:dict(long=int((long & (z[:,-4]>0)).sum()),short=int((short & (z[:,-4]>0)).sum())) for name,z in mat.items()}
    if len(sys.argv)>2:
        print(json.dumps(dict(support=support,closure=int(active[ii].sum()),coverage=int(ok[ii].sum()))));return
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if mon.any() and ((train&(z[:,-4]>0)).sum()>=40 or name=="simple"):pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,support=support,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
