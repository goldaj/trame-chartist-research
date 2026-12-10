"""D1-928: existential distinct leaders without consensus."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit




PROTOCOL="D1-928-preregistered"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=12
POPC=np.array([i.bit_count() for i in range(8)])
def cuts(a):
    n=len(a)
    h=np.zeros((n,3),dtype=np.int16);e=h.copy()
    ii=np.arange(n);prev=np.full(n,-1);res=np.zeros((n,4),int)
    for k,j in enumerate(a.T+1,1):
        h[ii,j]+=1;e[ii,j]+=j!=prev;prev=j
        if k<3:continue
        pos=(h>0).all(1)
        u=(h==h.max(1,keepdims=True))@np.array([1,2,4]);v=(e==e.max(1,keepdims=True))@np.array([1,2,4]);w=1<<j
        yes=pos&((u|v|w)==7)&(POPC[u|v]>=2)&(POPC[u|w]>=2)&(POPC[v|w]>=2)
        forced=pos&((u&v)==0)&((u&w)==0)&((v&w)==0)
        strict=forced
        for x,y in ((0,1),(0,2),(1,2)):strict=strict&(h[:,x]!=h[:,y])&(e[:,x]!=e[:,y])
        for i,b in enumerate((yes&((u&v&w)==0),yes,forced,strict)):
            res[(res[:,i]==0)&b,i]=k
    return res
def check():
    check_midnight(1577836800)
    w=np.array(np.unravel_index(np.arange(3**W),[3]*W)).T.astype(np.int8)-1
    z=cuts(w)
    assert tuple((z>0).sum(0))==(384744,439344,30288,8220)
    np.testing.assert_equal(cuts(w[::127]),cuts(-w[::127]))
    for k in range(3,W+1):
        np.testing.assert_equal(cuts(w[::127,:k]),np.where(z[::127]<=k,z[::127],0))
def words(t,h,end):
    grid=end[:,None]-tr.H1*np.arange(W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1)
    open_=h[ix,0];close=h[ix,3]
    ok=(t[ix]==grid).all(1)&np.isfinite(open_).all(1)&np.isfinite(close).all(1)&(open_>0).all(1)&(close>0).all(1)
    b=np.log(close[ok]/open_[ok])
    return np.where(abs(b)>.001,np.sign(b),0).astype(np.int8),ok

def coords(a,n):
    i=np.arange(len(a));k=np.maximum(n-1,0);d=np.maximum(n,1)
    return np.c_[n/W,a.cumsum(1)[i,k]/d,(a==0).cumsum(1)[i,k]/d,(a>0).cumsum(1)[i,k]/d]*(n>0)[:,None]

def make(t,rows,end):
    a,ok=words(t,rows,end)
    f,r,b,s=cuts(a).T
    m=np.c_[np.ones(len(a)),np.mean(a<0,1),np.mean(a==0,1),np.mean(a>0,1),np.mean(a[:,1:]!=a[:,:-1],1),a[:,-1]]
    primary=coords(a,f)
    duration=primary.copy();duration[:,1:]=0
    data=dict(front=primary,alt=coords(a,r),forced=coords(a,b),strict=coords(a,s),matched=coords(a,r*(f>0)),duration=duration,simple=np.zeros_like(primary))
    out={}
    for k,v in data.items():
        w=np.zeros((len(end),m.shape[1]+4));w[ok]=np.c_[m,v];out[k]=w
    return out,ok,out["front"][:,-4]>0
def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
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
