"""D1-962: capacity-gap echo made possible by a causal ternary alphabet."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1061-echo-terminal-pre"
W=18
C=24
def cuts(w,pause=False):
    n=len(w);z=np.zeros(n,int);a=z.copy();b=z.copy();c=z.copy()
    fast=np.zeros((n,2),int);slow=fast.copy();start=fast.copy();done=fast.copy();dur=fast.copy()
    info=np.zeros((n,w.shape[1],3),int)
    for j,k in enumerate(w.T,1):
        pre=slow-fast
        shift=np.where(k[:,None]==[-1,1],1,-1)
        if pause:shift[k==0]=0
        slow=np.clip(slow+shift,0,2);fast=np.clip(fast+shift,0,1);q=slow-fast
        start[(q==1)&(pre==0)]=j
        m=(q==0)&(pre==1);done[m]=j;dur[m]=(j-start)[m]
        on=(done>0).all(1)&m.any(1)
        # Compare actual start of the episode that just completed with end of the other.
        side=np.argmax(done,axis=1);ii=np.arange(n)
        gap=j-dur[ii,side]-done[ii,1-side]
        clean=on&(gap>0)
        a[(a==0)&clean&(dur[:,0]==dur[:,1])]=j
        b[(b==0)&clean]=j;c[(c==0)&on]=j
        info[:,j-1,:]=np.c_[dur,gap]
    return a,b,c,info
def check():
    w=np.array([[-1,-1,0,1,1,-1,-1],[-1,-1,-1,1,1,-1,-1]])
    a,b,c,_=cuts(w)
    np.testing.assert_equal(a,[7,0]);np.testing.assert_equal(b,[7,0])
    np.testing.assert_equal(cuts(w,True)[0],[0,0]);np.testing.assert_equal(cuts(-w)[:3],[a,b,c])
    for end in range(1,len(w.T)+1):
        s=np.array([a,b,c]);np.testing.assert_equal(cuts(w[:,:end])[:3],np.where(s<=end,s,0))
def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,c,v=[rows[j,k] for k in (0,3,4)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    r=np.where(v[valid]>0,np.log(c[valid]/o[valid]),0)
    thr=np.quantile(np.abs(r[:,:C]),1/3,axis=1)
    raw=np.sign(r[:,C:]).astype(int)
    w=raw*(np.abs(r[:,C:])>thr[:,None])
    a,b,c,f=cuts(w);p,_,_,fs=cuts(w,True);u,_,_,fu=cuts(raw);ii=np.arange(len(w))
    m=np.c_[np.ones(len(w)),*[np.mean(w==i,axis=1) for i in (-1,0,1)],np.mean(w[:,1:]!=w[:,:-1],axis=1)]
    def co(k,g=f):
        n=np.maximum(k,1);j=n-1
        return np.c_[k/W,w[ii,j],g[ii,j,0]/W,g[ii,j,1]/W,g[ii,j,2]/W]*(k>0)[:,None]
    active=a>0
    out={}
    val=co(a)
    k=np.maximum(a,1)-1
    neutral=((w[ii,k]==0)&active).astype(float)
    signed=val[:,1]
    core=val*np.array([1,0,0,0,0])
    def f(x):out=core.copy();out[:,1]=x;return out
    for name,val in dict(front=f(neutral),signed=f(signed),original=val,duration=core,histogram=core*0).items():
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
