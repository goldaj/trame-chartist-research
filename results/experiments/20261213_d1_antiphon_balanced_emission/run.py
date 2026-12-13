"""D1-738: repeat the direction word with opposite path bits."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="4a35bf5821f63c5143b0a9744670e327ba74a83a"
def pack(s,v,echo=False):
    n,w=s.shape
    out=np.zeros((n,5))
    for k in range(5,w):
        now=s[:,k-2:k+1]; path=v[:,k-2:k+1]
        for j in range(k-4):
            good=(out[:,0]==0)&(now!=0).all(1)&(now==s[:,j:j+3]).all(1)
            if not echo:good&=(path!=v[:,j:j+3]).all(1)
            out[good]=np.c_[np.ones(n),np.full(n,(k+1)/24),np.full(n,(k-j-2)/24),
                            now[:,-1],path.mean(1)][good]
    return out


def check():
    s=np.array([[1,-1,1,1,-1,1]])
    v=np.array([[0,1,1,1,0,0]],bool)
    z=np.array([[0,1,1,0,1,1]],bool)
    a=pack(s,v)
    assert a[0,1]==6/24 and a[0,2]==3/24
    assert not pack(s,z)[0,0] and pack(s,z,True)[0,0]
    np.testing.assert_array_equal(a,pack(np.c_[s,[0]],np.c_[v,[False]]))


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
    _s,_a,prev,_proxy,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    good=oo&ok&op
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    old=rich&~short
    assert np.max(ts[old])<np.min(ts[short])
    def rat(u,d):
        v=np.full(u.shape,np.nan)
        np.divide(np.round(u,12),np.round(d,12),out=v,where=np.round(d,12)>0)
        return v
    r,lag=rat(b,a),rat(prev,_a)
    m=float(np.nanmedian(r[old]))
    assert m>2 and np.isfinite(m)
    actual=pack(s,r>m)
    before=pack(s,lag>m)
    fixed=pack(s,r>2)
    assert not (fixed[ii][good[ii],0]>0).any()
    # Ignore tokens with any unavailable lagged bit at either repeated triplet.
    # A full lag-day no-zero condition is deliberately conservative, identical for both matched arms.
    lag_avail=np.isfinite(lag).all(1)
    true_mask=(actual[:,0]>0)&good
    delay_mask=(before[:,0]>0)&good&lag_avail
    both=true_mask&delay_mask
    def run_arm(x,mask):
        train=short&mask
        valid=mask[ii]
        z=q.copy()
        if train.sum()>=30 and np.unique(yy[train]).size==2 and valid.any():
            z[valid]=np.clip(q[valid]+.5*fit(x,yy,train,ii[valid]),0,1)
        assert np.array_equal(z[~valid],q[~valid])
        return (int(train.sum()),int(valid.sum()),z)
    def score(p0,e):
        if not (np.any(y[e]) and np.any(~y[e])):return None
        d=p0>p
        return float((d[e&y].mean()+(~d[e&~y]).mean())/2)
    def replay():
        o={}
        choices={}
        for name,x,mask in [('real',actual,true_mask),('delayed',before,delay_mask),('original',fixed,(fixed[:,0]>0)&good),('paired_real',actual,both),('paired_delayed',before,both)]:
            n,k,z=run_arm(x,mask)
            choices[name]=z
            o[name]=dict(train=n,monitor=k,full=score(z,np.ones(len(y),bool)),matched=score(z,both[ii]),flip=int(((z>p)!=(q>p)).sum()))
        return o,choices
    o,x=replay();o2,x2=replay();assert o==o2 and all(np.array_equal(x[k],x2[k]) for k in x)
    nz=np.isfinite(r[ii])&good[ii,None]
    print(json.dumps(dict(n=len(y),high_monitor=float((r[ii][nz]>m).mean()),threshold=m,baseline=score(q,np.ones(len(y),bool)),matched_baseline=score(q,both[ii]),o=o),sort_keys=True))
if __name__=="__main__":
    run(None)
