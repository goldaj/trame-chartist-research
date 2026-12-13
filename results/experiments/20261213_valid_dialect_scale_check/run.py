"""D1-742: previous day selects the stopping relation."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="eb8f80227c1db5a8a4c4ed5761746a322dde480f"
def route(s,move):
    civil=np.sign(s.sum(1)); net=np.sign(np.round((s*move).sum(1),12))
    return np.where(civil*net>0,-1,1)


def pack(s,w,mode):
    n,d=s.shape
    x=s.cumsum(1)/np.arange(1,d+1)
    g=np.round((s*w).cumsum(1),12)
    den=w.cumsum(1)
    v=np.divide(g,den,out=np.zeros_like(g),where=den>0)
    out=np.zeros((n,5))
    links=(np.sign(x)*np.sign(v))==mode[:,None]
    for k in range(4,d):
        hit=(out[:,0]==0)&links[:,k]&links[:,k-1]
        out[hit]=np.c_[np.ones(n),np.full(n,(k+1)/24),mode,x[:,k],v[:,k]][hit]
    return out


def check():
    s=np.array([[1,1,1,-1,1]])
    p=np.array([[1.,1.,1.,.1,1.]])
    on=np.ones(1)
    f=pack(s,p,on)
    assert f[0,1]==5/24 and not pack(s,p,-on)[0,0]
    np.testing.assert_array_equal(f,pack(np.c_[s,[-1]],np.c_[p,[20]],on))
    assert route(s,p)[0]==-1


def daily_fields(ht,hx,mt,mx,end):
    w=end[:,None]-tr.H1*np.arange(24,-1,-1)
    j=np.minimum(np.searchsorted(ht,w),len(ht)-1)
    i=np.minimum(np.searchsorted(mt,w),len(mt)-1)
    h=np.log(hx[j,3]);m=np.log(mx[i,3])
    sign=lambda a:np.sign(np.round(a,12))
    hsign=sign(np.diff(h,axis=1));msign=sign(np.diff(m,axis=1))
    nv=np.r_[0,np.cumsum(mx[:,4]>0,dtype=np.int32)]
    pref=np.r_[0,np.cumsum(abs(np.diff(np.log(mx[:,3]))))]
    travel=np.diff(pref[i],axis=1)
    ok=(ht[j]==w).all(1)&(mt[i]==w).all(1)&(np.diff(i,axis=1)==60).all(1)&(np.diff(nv[i[:,::6]+1],axis=1)>0).all(1)
    agree=(hsign==msign).all(1)
    return hsign,abs(np.diff(h,axis=1)),travel,np.log(hx[j[:,1:],1]/hx[j[:,1:],2]),ok&agree

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    s,a,b,proxy,ok=daily_fields(ht,hx,mt,mx,end)
    sp,ap,prev,_proxy,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    sw,aw,_week,_q,ow=daily_fields(ht,hx,mt,mx,end-7*tr.DAY)
    good=oo&ok&op&ow
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    mode=route(sp,ap)
    a=pack(s,b,np.ones(len(s)))
    d=pack(s,b,-np.ones(len(s)))
    x=pack(s,b,mode)
    union=(a[:,0]>0)&(d[:,0]>0)&good
    train=rich&union
    valid=union[ii]
    sel=ii[valid]
    assert np.array_equal(x[union],np.where(mode[union,None]>0,a[union],d[union]))
    keep=[1,3,4]
    m=(a[:,keep]+d[:,keep])/2
    delta=(a[:,keep]-d[:,keep])/2
    interact=mode[:,None]*delta
    assert np.abs((m+interact)[union]-x[union][:,keep]).max()<1e-14
    f={'dynamic':np.c_[mode,x[:,keep]],'reconstructed':np.c_[mode,m+interact],'average':np.c_[mode,m],
       'plain_contrast':np.c_[mode,m,delta],'oriented_contrast':np.c_[mode,m,interact]}
    if train.sum()<30 or not valid.any():
        print(json.dumps(dict(n=len(y),train=int(train.sum()),eval=int(valid.sum()),status='abstain')))
        return
    z={k:q.copy() for k in ('TWIN',*f)}
    scale={}
    for k,v in f.items():
        h=v[train]
        scale[k]=np.maximum(1.,h.std(0)).tolist()
        assert scale[k]==[1.]*h.shape[1]
        mu=h.mean(0)
        u=h-mu
        e=v[sel]-mu
        coef=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(yy[train]-yy[train].mean())/len(u))
        reconstructed=e@coef
        native=fit(v,yy,train,sel)
        assert np.array_equal(reconstructed,native)
        z[k][valid]=np.clip(q[valid]+.5*native,0,1)
    rms=np.sqrt((delta[train]**2).mean(0))
    assert np.array_equal(rms,np.sqrt((interact[train]**2).mean(0)))
    abs_target_centered=yy[train]-yy[train].mean()
    ordinary=(delta[train]-delta[train].mean(0)).T@abs_target_centered/train.sum()
    oriented=(interact[train]-interact[train].mean(0)).T@abs_target_centered/train.sum()
    assert np.max(np.abs(z["dynamic"]-z["reconstructed"]))<1e-14
    assert np.array_equal(z["dynamic"]>p,z["reconstructed"]>p)
    ref=q>p
    def metrics(v,m):
        h=y&m;l=~y&m;d=v>p;fl=m&(d!=ref)
        return dict(ba=float((d[h].mean()+(~d[l]).mean())/2),repair=int((fl&(d==y)).sum()),harm=int((fl&(d!=y)).sum()))
    assert np.any(y[valid]) and np.any(~y[valid])
    print(json.dumps(dict(n=len(y),train=int(train.sum()),eval=int(valid.sum()),agree=int((mode[ii][valid]>0).sum()),scale=scale,rms=rms.tolist(),train_target_moments={'ordinary':ordinary.tolist(),'oriented':oriented.tolist()},models={k:dict(full=metrics(v,np.ones(len(y),bool)),matched=metrics(v,valid)) for k,v in z.items()}),sort_keys=True))
if __name__=="__main__":
    run(None)
