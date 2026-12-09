"""D1-741: close when a revolving intransitive vote resolves."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="084c4f75ad57c5c08fda1fcdc4328e90db875108"
def pack(a,b,c,cycle_only=False):
    x=np.round(np.stack((a,b,c),axis=2),12)
    n,w=a.shape
    out=np.zeros((n,5));prev_cycle=np.zeros(n,bool)
    for k in range(2,w):
        t=x[:,k-2:k+1,:]
        d=t[:,:,None,:]-t[:,None,:,:]
        wins=(d>0).sum(3)>=2
        nwin=wins.sum(2)
        complete=wins.sum((1,2))==3
        cycle=complete&(nwin==1).all(1)
        champ=nwin.argmax(1)
        resolved=prev_cycle&complete&(nwin.max(1)==2)&(champ<2)
        good=(out[:,0]==0)&(cycle if cycle_only else resolved)
        encoded=np.zeros(n) if cycle_only else (champ+1)/3
        out[good]=np.c_[np.ones(n),np.full(n,(k+1)/24),encoded,np.sign(a[:,k]),
                        (d[:,2,1,:]>0).mean(1)][good]
        prev_cycle=cycle
    return out


def check():
    a,b,c=(np.array([q]) for q in ([3,2,1,0],[1,3,2,0],[2,1,3,0]))
    r=pack(a,b,c)
    assert r[0,1]==4/24 and r[0,2]==1/3 and pack(a,b,c,True)[0,1]==3/24
    assert not pack(a,a,a)[0,0]
    np.testing.assert_array_equal(r,pack(np.c_[a,[3]],np.c_[b,[3]],np.c_[c,[3]]))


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
    vol=np.diff(np.r_[0,np.cumsum(mx[:,4])][i+1],axis=1)
    return hsign,np.diff(h,axis=1),travel,np.log(hx[j[:,1:],1]/hx[j[:,1:],2]),vol,ok&agree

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
    s,a,b,proxy,vol,ok=daily_fields(ht,hx,mt,mx,end)
    _s,_a,prev,_proxy,_vol,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    good=oo&ok&op
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=dict(full=pack(a,b,vol),native=pack(a,proxy,vol),shifted=pack(a,prev,vol),cycle=pack(a,b,vol,True))
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(24*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            assert eligible.any() and c.any()
            pp[k]=q.copy();pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_hours=age,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
