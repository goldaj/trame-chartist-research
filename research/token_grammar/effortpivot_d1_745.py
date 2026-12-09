"""D1-745: first sign reversal from removing the largest effort."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="035afceeb05cf8a93fa2eedb076f1ba838ee7a20"
def pack(net,effort,last=False):
    n,w=net.shape
    out=np.zeros((n,5))
    s=np.round(net.cumsum(1),12)
    total=abs(net).cumsum(1)
    rows=np.arange(n)
    for k in range(3,w):
        j=np.full(n,k) if last else np.round(effort[:,:k+1],12).argmax(1)
        n0=net[rows,j]
        alt=np.round(s[:,k]-n0,12)
        hit=(s[:,k]*alt<0)&(out[:,0]==0)
        frac=np.divide(abs(n0),total[:,k],out=np.zeros(n),where=total[:,k]>0)
        out[hit]=np.c_[np.ones(n),np.full(n,(k+1)/24),(j+1)/24,np.sign(s[:,k]),frac][hit]
    return out


def check():
    net=np.array([[3.,-1.,-1.,1.]])
    effort=np.array([[8.,2.,2.,1.]])
    x=pack(net,effort)
    assert x[0,1]==4/24 and x[0,2]==1/24
    assert not pack(np.array([[3.,-1.,-1.,3.]]),effort)[0,0]
    np.testing.assert_array_equal(x,pack(np.c_[net,[5]],np.c_[effort,[20]]))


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
    mat=dict(full=pack(a,b),native=pack(a,abs(a)),shifted=pack(a,prev),latest=pack(a,b,True))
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
