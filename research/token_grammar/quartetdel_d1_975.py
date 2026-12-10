"""D1-975: quartet whose violating split survives every column deletion."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-975-quartet-deletion-pre"
W=24
C=24
PAIRS=[(0,1,2,3),(0,2,1,3),(0,3,1,2)]
def masses(x):
    z=x[:,:,:,None]>=np.array([1,2])
    return np.stack([((z[:,a]==z[:,b])&(z[:,c]==z[:,d])&(z[:,a]!=z[:,c])).sum(2) for a,b,c,d in PAIRS],axis=2)
def robust(x):
    c=masses(x);m=c.sum(1);lo=m.min(1);mine=m==lo[:,None]
    plain=mine.sum(1)==1
    strict=plain&(mine|(m-c.max(1)>lo[:,None])).all(1)
    deleted=m[:,None,:]-c
    loose=plain&((deleted==deleted.min(2)[:,:,None]).sum(2)==1).all(1)
    return strict,loose,plain,m,c
def cuts(w):
    n=len(w);z=np.zeros(n,int);a=z.copy();b=z.copy();c=z.copy();d=z.copy()
    f=np.zeros((n,w.shape[1],4));g=f.copy()
    for k in range(3,w.shape[1]//4+1):
        j=4*k;x=w[:,:j].reshape(n,4,k)
        y=np.stack([np.roll(x[:,i],r,axis=1) for i,r in enumerate([0,1,0,-1])],axis=1)
        strict,loose,plain,p,pv=robust(x); sr,lr,pr,q,qv=robust(y)
        a[(a==0)&strict]=j;b[(b==0)&sr]=j;c[(c==0)&loose]=j;d[(d==0)&plain]=j
        f[:,j-1]=np.c_[p,pv.max(2).sum(1)]/(2*k);g[:,j-1]=np.c_[q,qv.max(2).sum(1)]/(2*k)
    return a,b,c,d,f,g
def check():
    w=np.array([[int(k) for k in s] for s in ["000102022120"]])
    a,b,c,d,f,g=cuts(w)
    np.testing.assert_equal(a,[0]);np.testing.assert_equal(c,[12])
    u=np.array([[int(k) for k in s] for s in ["0000001111001111"]])
    np.testing.assert_equal(cuts(u)[0],[16])
    np.testing.assert_equal(cuts(2-u)[:4],cuts(u)[:4])
    ext=np.c_[u,2*np.ones((1,8),int)];q=np.stack(cuts(ext)[:4])
    for end in range(1,25):
        np.testing.assert_equal(cuts(ext[:,:end])[:4],np.where(q<=end,q,0))
def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,c,v=[rows[j,k] for k in (0,3,4)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    r=np.where(v[valid]>0,np.log(c[valid]/o[valid]),0.)
    lo,hi=np.quantile(r[:,:C],[1/3,2/3],axis=1)
    w=(r[:,C:]>lo[:,None]).astype(int)+(r[:,C:]>hi[:,None]).astype(int)
    a,b,c,d,f,g=cuts(w);ii=np.arange(len(w))
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in range(3)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k,source=f,keep=True):
        j=np.maximum(k,1)-1
        return np.c_[k/W,(source[ii,j] if keep else np.zeros((len(k),4)))]*(k>0)[:,None]
    active=a>0
    out={}
    for name,val in dict(front=co(a),loose=co(c),plain=co(d),rotated=co(b,g),matched=co(a,g),duration=co(a,keep=False),histogram=co(a)*0).items():
        z=np.zeros((len(end),m.shape[1]+5));z[valid]=np.c_[m,val];out[name]=z
    return out,valid,out["front"][:,-5]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2012-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;early=(ts<emb)&ok;long=early&(ts>=stamp("2013-01-01"));short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()))
        for label,train in (("long",long),("short",short),("early",early)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
