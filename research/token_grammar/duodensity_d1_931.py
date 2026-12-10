"""D1-931: forced next letter under ambiguous interleaved rhythm."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-931-preregistered"
from research.trame_parallel.valid_midnight_marker import check_midnight
W=10

def table(b=(0,0,1,1)):
    a=(0,1,1);n=np.arange(4096);v=np.zeros((4096,2),dtype=int)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            live=((n>>(4*i+j))&1).astype(bool)
            v[live,x]|=1<<(4*((i+1)%3)+j)
            v[live,y]|=1<<(4*i+(j+1)%4)
    return v
T=table()
ALT=table((0,1,0,1))
def cuts(a,T=T):
    mask=np.full(len(a),4095);out=np.zeros((len(a),3),dtype=int)
    for k,j in enumerate(a.T,1):
        m=j!=0;mask[m]=T[mask[m],(j[m]+1)//2]
        p=(mask&(mask-1))!=0
        u=(T[mask,0]!=0)^(T[mask,1]!=0)
        for i,r in enumerate((p&u,(mask!=0)&~p,mask==0)):
            out[(out[:,i]==0)&r&m,i]=k
    return out
def check():
    check_midnight(1577836800)
    w=2*np.array(np.unravel_index(np.arange(2**10),[2]*10)).T-1
    r=cuts(w)
    assert tuple((r>0).sum(0))==(522,661,614)
    f=cuts(w,ALT)[:,0]; assert (f>0).sum()==996 and (f!=r[:,0]).sum()==866
    np.testing.assert_array_equal(f,cuts(w,table((1,0,1,0)))[:,0])
    for k in range(1,11):np.testing.assert_array_equal(cuts(w[:,:k]),np.where(r<=k,r,0))

def words(t,h,end):
    grid=end[:,None]-tr.H1*np.arange(W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=h[ix,:4]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
    b=np.log(p[ok,:,3]/p[ok,:,0])
    return np.where(np.abs(b)>.001,np.sign(b),0).astype(int),ok
def coords(a,n):
    i=np.arange(len(a));k=np.maximum(n-1,0);d=np.maximum(n,1)
    return np.c_[n/W,a.cumsum(1)[i,k]/d,(a==0).cumsum(1)[i,k]/d,(a>0).cumsum(1)[i,k]/d]*(n>0)[:,None]
def make(t,rows,end):
    a,ok=words(t,rows,end)
    orig=cuts(a)[:,0];f=cuts(a,ALT)[:,0];both=(orig>0)&(f>0)
    m=np.c_[np.ones(len(a)),np.mean(a<0,1),np.mean(a==0,1),np.mean(a>0,1),np.mean(a[:,1:]!=a[:,:-1],1),a[:,-1]]
    primary=coords(a,f)
    duration=primary.copy();duration[:,1:]=0
    data=dict(front=primary,original=coords(a,orig),matched_alt=coords(a,f*both),matched_original=coords(a,orig*both),duration=duration,simple=np.zeros_like(primary))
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
