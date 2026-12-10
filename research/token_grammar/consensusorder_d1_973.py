"""D1-973: order of first exclusive contributors to the median."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-973-consensus-order-pre"
W=18
C=24
def cuts(w):
    n=len(w);z=np.zeros(n,int);a=z.copy();b=z.copy();c=z.copy()
    f=np.zeros((n,w.shape[1],7),float)
    for k in range(3,w.shape[1]//3+1):
        j=3*k;x=w[:,:j].reshape(n,3,k)
        s=np.roll(x[:,1],1,axis=1)
        p=np.stack([x[:,0],s,np.roll(x[:,2],-1,axis=1)],axis=1)
        def detect(q):
            med=np.sort(q,axis=1)[:,1]
            equal=q==med[:,None,:]
            sole=equal&(equal.sum(1)[:,None,:]==1)
            ghost=~equal.all(2).any(1)
            strict=ghost&sole.any(2).all(1)
            return ghost,strict,med,sole
        g,r,m,e=detect(x);_,control,_,_=detect(p)
        a[(a==0)&r]=j;b[(b==0)&g]=j;c[(c==0)&control]=j
        first=np.argmax(e,axis=2)
        parity=((first[:,0]>first[:,1]).astype(int)+(first[:,0]>first[:,2])+(first[:,1]>first[:,2]))%2
        orientation=np.sign(first[:,2]-first[:,0])
        f[:,j-1]=np.c_[m.mean(1)/2,(e.sum(2).max(1)-e.sum(2).min(1))/k,e.sum((1,2))/k,np.mean(np.abs(x-m[:,None,:]),axis=(1,2))/2,np.mean(m[:,1:]!=m[:,:-1],axis=1),parity,orientation]
    return a,b,c,f
def check():
    w=np.array([[int(k) for k in s] for s in ["021210102","021210021"]])
    a,b,c,f=cuts(w)
    np.testing.assert_equal(a,[9,0]);np.testing.assert_equal(b,[9,0])
    g=cuts(w.reshape(2,3,3)[:,[1,0,2],:].reshape(2,9))[3]
    assert f[0,8,5]!=g[0,8,5]
    np.testing.assert_equal(cuts(2-w)[:3],[a,b,c])
    np.testing.assert_equal(cuts(w.reshape(2,3,3)[:,[2,0,1],:].reshape(2,9))[0],a)
    for end in range(1,len(w.T)+1):
        q=np.array([a,b,c]);np.testing.assert_equal(cuts(w[:,:end])[:3],np.where(q<=end,q,0))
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
    a,b,c,f=cuts(w);ii=np.arange(len(w))
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in range(3)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k,kind="rich"):
        j=np.maximum(k,1)-1
        z=f[ii,j,:4].copy()
        if kind=="order":z[:,2:]=f[ii,j,5:7]
        elif kind=="parity":z[:,2]=f[ii,j,5];z[:,3]=0
        elif kind=="reverse":z[:,2]=f[ii,j,5];z[:,3]=-f[ii,j,6]
        elif kind=="no_order":z[:,2:]=0
        elif kind=="duration":z[:,:]=0
        return np.c_[k/W,z]*(k>0)[:,None]
    active=a>0
    out={}
    for name,val in dict(front=co(a,"order"),old=co(a),parity=co(a,"parity"),no_order=co(a,"no_order"),reverse=co(a,"reverse"),duration=co(a,"duration"),histogram=co(a)*0).items():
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
