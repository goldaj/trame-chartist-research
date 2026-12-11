"""D1-1055: two binary streams lose a common minimum-error feedback rule."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-1055-binary-feedback-split-pre"
from functools import lru_cache
W=9
C=24
POW=2**np.arange(W-1,-1,-1)
COEF=np.arange(16);OLDMASK=0x0f0f
def table(n):
    w=(np.arange(1<<n)[:,None]>>np.arange(n-1,-1,-1))&1
    e=np.zeros((len(w),16),dtype=np.int16)
    for i in range(3,n):
        z=(w[:,i-3:i]@np.array([4,2,1]))[:,None]&COEF
        e+=(((z^(z>>1)^(z>>2))&1)^(COEF>>3))!=w[:,i,None]
    q=e.min(1);m=(e==q[:,None])@(1<<COEF)
    e2=np.where((COEF&4)==0,e,100);q2=e2.min(1);m2=(e2==q2[:,None])@(1<<COEF)
    mixed=((w[:,3:]>0).any(1)&(w[:,3:]==0).any(1))
    return e,q,m,q2,m2,mixed
TABLE={n:table(n) for n in range(6,W+1)}
def cuts(a,b):
    x=a@POW;y=b@POW
    k=np.zeros(len(a),int);d=k.copy();g=k.copy();p=k.copy();q=k.copy()
    for n in range(7,W+1):
        ea,loss,m,ls,ms,mix=TABLE[n];_,_,old,_,olds,_=TABLE[n-1]
        i=x>>(W-n);j=y>>(W-n)
        keep=mix[i]&mix[j]
        ix=(k==0)&keep&(loss[i]<=1)&(loss[j]<=1)&((old[i>>1]&old[j>>1])!=0)&((m[i]&m[j])==0)
        iy=(q==0)&keep&(ls[i]<=1)&(ls[j]<=1)&((olds[i>>1]&olds[j>>1])!=0)&((ms[i]&ms[j])==0)
        k[ix]=n;q[iy]=n
        p[ix]=loss[i[ix]]+loss[j[ix]]
        d[ix]=(ea[i[ix]]+ea[j[ix]]).min(1)-p[ix]
        g[ix]=((m[i[ix]]&OLDMASK)==0).astype(int)+((m[j[ix]]&OLDMASK)==0).astype(int)
    return k,d,g,p,q
def check():
    i=np.arange(1<<W)
    w=(i[:,None]>>np.arange(W-1,-1,-1))&1
    k,d,g,p,q=cuts(np.repeat(w,1<<W,axis=0),np.tile(w,(1<<W,1)))
    np.testing.assert_equal(np.bincount(k,minlength=10),[168388,0,0,0,0,0,0,40288,26360,27108])
    assert np.bincount(d[k>0],minlength=3).tolist()==[0,86616,7140] and int((q>0).sum())==73224
def disjoint(origins,unit):
    if len(origins)==0:return 0
    n=0;last=origins[0]-W*unit
    for x in origins:
        if x-last>=W*unit:n+=1;last=x
    return n
def make(t,rows,end):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(t[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; t=days[keep]; rows=np.c_[rows[g[:,0],0],rows[g,1].max(1),rows[g,2].min(1),rows[g[:,-1],3],rows[g,4].sum(1)]
    grid=end[:,None]-tr.DAY*np.arange(C+W,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c,v=[rows[j,k] for k in range(5)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(l>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(h).all(1)&np.isfinite(l).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    o,h,l,c,v=[z[valid] for z in (o,h,l,c,v)]
    price=c>o
    wick=(h-np.maximum(o,c))>(np.minimum(o,c)-l)
    past=np.median(v[:,1:C+1],axis=1)
    jj=slice(C+1,None);lag=slice(C,-1)
    a=price[:,jj].astype(int);b=wick[:,jj].astype(int);vol=(v[:,jj]>past[:,None]).astype(int)
    k,d,g,p,s=cuts(a,b);l,ld,lg,lp,_=cuts(price[:,lag],wick[:,lag]);wk,wd,wg,wp,_=cuts(a,vol)
    context=np.c_[np.ones(len(a)),a.mean(1),b.mean(1),vol.mean(1),np.mean(a!=b,axis=1),np.mean(b!=vol,axis=1),np.mean(a[:,1:]!=a[:,:-1],axis=1),np.mean(b[:,1:]!=b[:,:-1],axis=1)]
    out={};zero=np.zeros(len(k),int)
    def token(t,d,g,p):return np.c_[t/W,d/2,g/2,p/2]
    for name,val in dict(front=token(k,d,g,p),masked=token(k,zero,zero,p),eligible=token(s,zero,zero,zero),lag=token(l,ld,lg,lp),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),wick=token(wk,wd,wg,wp)).items():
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
    local=ok&active
    mm=local[ii]
    for name in ("front","masked","duration","histogram"):
        w=mat[name];pkey="route_"+name;pp[pkey]=q.copy()
        if (long&local).sum()>=40 and mm.any():
            pp[pkey][mm]=np.clip(q[mm]+.5*fit(w,yy,long&local,ii[mm]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,length_hist=np.bincount(np.rint(mat["front"][ii,-4]*W).astype(int)).tolist(),disjoint_monitor=disjoint(t[(ok&active)[ii]],tr.DAY),disjoint_train=disjoint(ts[long&active],tr.DAY),coverage=int(ok[ii].sum()),active_gap=np.bincount(np.rint(mat["front"][ii][(ok&active)[ii],-3]*2).astype(int),minlength=3).tolist(),counts=counts,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))












