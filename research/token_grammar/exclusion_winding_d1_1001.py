"""D1-1001: net winding at the identical exclusion reunion."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1001-exclusion-winding-pre"
W=8
C=24
def cuts(symbols):
    n,w=symbols.shape
    x=np.full(n,5,int); y=x.copy()
    d=np.zeros(n,int);k=d.copy();state=d.copy(); p=d.copy();q=d.copy();f=d.copy()
    def edge(p,a):
        src=1<<a;dst=1<<((a+1)&3)
        return np.where(((p&src)!=0)&((p&dst)==0),src|dst,0)
    for i in range(w):
        a=symbols[:,i]; b=(a+1)&3
        ea,eb=edge(x,a),edge(x,b)
        p+=(ea>0).astype(int)+(eb>0);x^=ea|eb
        fa=edge(y,a);y^=fa; fb=edge(y,b);y^=fb;q+=(fa>0).astype(int)+(fb>0)
        d[(d==0)&(x!=y)]=i+1
        z=(d>0)&(k==0)&(x==y)
        k[z]=i+1; state[z]=x[z];f[z]=q[z]-p[z]
    assert np.all(f%4==0)
    return k,d,state,f

def check():
    w=(np.arange(65536)[:,None]>>(2*np.arange(8)))&3
    k,d,_,f=cuts(w)
    assert (f==4).sum()==6420 and np.isin(f,[0,4]).all()
    np.testing.assert_equal(np.bincount(k,minlength=9),[29588,0,0,8192,5120,6656,5632,5488,4860])
    np.testing.assert_equal(np.bincount(d,minlength=9),[14080,0,16384,8192,8192,6144,5120,4096,3328])
    for key in range(3,9):
        z=w[k==key].copy(); a=cuts(z);z[:,key:]^=3;b=cuts(z)
        for av,bv in zip(a,b):np.testing.assert_equal(av,bv)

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
    v=v[valid]
    vm=np.median(v[:,:C],axis=1); rm=np.median(r[:,:C],axis=1)
    x=(v[:,C:]>vm[:,None]).astype(int); y=(r[:,C:]>rm[:,None]).astype(int)
    yl=(r[:,C-1:-1]>rm[:,None]).astype(int)
    word=2*x+y; delayed=2*x+yl
    k,d,s,f=cuts(word); l,ld,ls,lf=cuts(delayed); sorted_k,*_=cuts(np.sort(word,axis=1))
    m=np.c_[np.ones(len(x)),x.mean(1),y.mean(1),np.mean(x[:,1:]!=x[:,:-1],axis=1),np.mean(y[:,1:]!=y[:,:-1],axis=1)]
    out={}
    def token(t,d,state,flux=0):
        separation=np.where((t>0)&(d>0),(t-d)/W,0.)
        opposite=(state==5)|(state==10)
        return np.c_[t/W,separation,opposite,(state!=0)&~opposite,np.broadcast_to(flux,t.shape)/4]
    zero=np.zeros(len(k),int)
    matched=(l>0)&(l<=k)
    for name,val in dict(front=token(k,d,s,f),nowinding=token(k,d,s),lag=token(l,ld,ls,lf),matched=token(k,np.where(matched,k-(l-ld),0),np.where(matched,ls,0),np.where(matched,lf,0)),duration=token(k,zero,zero),histogram=token(zero,zero,zero),diverge=token(d,zero,zero),sorted=token(sorted_k,zero,zero),stateonly=token(k,zero,s)).items():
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
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-5]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,winding=int((mat["front"][ii,-1]>0).sum()),coverage=int(ok[ii].sum()),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
