"""D1-1031: gaps of equally optimal echo switch dates."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1031-echo-switch-gaps-pre"
W=12
C=24
POW=2**np.arange(W-1,-1,-1)
def scan(w):
    a=[0];b=[0]
    for i in range(2,len(w)):
        a.append(a[-1]+(w[i]!=w[i-1]));b.append(b[-1]+(w[i]!=w[i-2]))
    stop=anygain=single=unique=0;direction=span=position=holes=0
    for n in range(6,W+1):
        m=n-2;A=a[m];B=b[m];best=100;opts=[]
        for j in range(2,m-1):
            for loss,d in ((a[j]+B-b[j],1),(b[j]+A-a[j],-1)):
                if loss<best:best=loss;opts=[]
                if loss==best:opts.append((j,d))
        if min(A,B)-best<2:continue
        if not anygain:anygain=n
        if len(set(d for _,d in opts))!=1:continue
        if not single:single=n
        if len(opts)==1:
            if not unique:unique=n
            continue
        if not stop:
            stop=n;direction=opts[0][1];span=opts[-1][0]-opts[0][0];position=opts[0][0]+2;holes=span+1-len(opts)
    return stop,direction,span,position,anygain,single,unique,holes
TABLE=np.array([scan(format(i,'012b')) for i in range(1<<W)])
def cuts(w):return TABLE[w@POW].T
def check():
    np.testing.assert_equal(np.bincount(TABLE[:,0],minlength=13),[3772,0,0,0,0,0,0,0,32,48,64,84,96])
    np.testing.assert_equal(TABLE,TABLE[::-1])
    assert (TABLE[:,-1]>0).sum()==56
    assert scan('011001010000')[:4]==(8,1,1,5)

def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c,v=[rows[j,k] for k in range(5)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(l>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(h).all(1)&np.isfinite(l).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    o,h,l,c,v=[z[valid] for z in (o,h,l,c,v)]
    r=np.log(c/o); wick=np.log(h/np.maximum(o,c))-np.log(np.minimum(o,c)/l)
    a=(r[:,C:]>0).astype(int);b=(wick[:,C:]>0).astype(int)
    x=(r[:,C-1:-1]>0).astype(int)
    k,d,g,p,j,s,u,gaps=cuts(a);l,ld,lg,lp,*_=cuts(x);wk,wd,wg,wp,*_=cuts(b)
    context=np.c_[np.ones(len(a)),a.mean(1),b.mean(1),np.mean(a!=b,axis=1),np.mean(a[:,1:]!=a[:,:-1],axis=1),np.mean(b[:,1:]!=b[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,g,p):
        return np.c_[t/W,d,g/W,p/W]
    va=(l>0)&(l<=k)
    for name,val in dict(front=token(k,d,g,gaps),interval=token(k,d,g,p),width=token(k,d,g,zero),direction=token(k,d,zero,zero),lag=token(l,ld,lg,lp),matched=token(k,np.where(va,ld,0),np.where(va,lg,0),np.where(va,lp,0)),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),anygain=token(j,zero,zero,zero),single=token(s,zero,zero,zero),unique=token(u,zero,zero,zero),wick=token(wk,wd,wg,wp)).items():
        z=np.zeros((len(end),context.shape[1]+4));z[valid]=np.c_[context,val];out[name]=z
    return out,valid,out["front"][:,-4]>0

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
        mon=has[ii]; arm_active=has&(z[:,-4]>0); counts[name]=dict(monitor=int(mon.sum()),long_train=int((long&has).sum()),short_train=int((short&has).sum()),active_train=int((long&arm_active).sum()),active_short=int((short&arm_active).sum()),active_early=int((early&arm_active).sum()))
        for label,train in (("long",long),("short",short),("early",early)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any() and (name=='histogram' or (train&arm_active).sum()>=40):pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),orientation_hist=np.bincount(1+mat["front"][ii,-3].astype(int),minlength=3).tolist(),span_hist=np.bincount(np.rint(mat["front"][ii,-2]*W).astype(int)).tolist(),gap_positive=int((mat["front"][ii,-1]>0).sum()),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))









