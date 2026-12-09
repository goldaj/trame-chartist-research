"""D1-760: opposing rank orders in volume and intrahour volume concentration."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.phasehandoff_d1_748 import daily_fields
PROTOCOL="411941d05992f8dee99251c11c76192679058eba"
def pack(v,c,s,free=False):
    n,w=v.shape;out=np.zeros((n,5))
    v=np.round(v,12);c=np.round(c,12)
    for k in range(2,w):
        a,b=v[:,k-2:k+1],c[:,k-2:k+1]
        l,r=a.argsort(1),b.argsort(1)
        reverse=(l==r[:,::-1]).all(1)&(np.diff(np.sort(a,axis=1),axis=1)>0).all(1)&(np.diff(np.sort(b,axis=1),axis=1)>0).all(1)
        hit=(out[:,0]==0)&reverse&(a>0).all(1)
        if not free:hit&=s[:,k]*s[:,k-2]<0
        rank=(a[:,[2]]>=a).sum(1)/3
        out[hit]=np.c_[np.ones(n),np.full(n,(k+1)/24),s[:,k],rank,c[:,k]][hit]
    return out


def check():
    a=np.array([[2,4,8]]);b=np.array([[.8,.5,.3]]);s=np.array([[1,1,-1]])
    z=pack(a,b,s)
    assert z[0,1]==3/24 and z[0,2]==-1 and z[0,3]==1
    assert not pack(a,np.array([[.8,.2,.3]]),s)[0,0]
    assert not pack(a,b,np.ones_like(s))[0,0]
    assert pack(a,b,np.ones_like(s),True)[0,0]
    np.testing.assert_array_equal(z,pack(np.c_[a,[3]],np.c_[b,[.2]],np.c_[s,[1]]))


def fields(ht,hx,mt,mx,end):
    s,_a,_b,_c,_d,ok=daily_fields(ht,hx,mt,mx,end)
    times=end[:,None,None]-tr.H1*np.arange(24,0,-1)[None,:,None]+60*np.arange(1,61)[None,None,:]
    j=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    vol=mx[j,4]
    total=vol.sum(2)
    weights=np.divide(vol,total[:,:,None],out=np.zeros_like(vol),where=total[:,:,None]>0)
    fine=np.square(weights).sum(2)
    coarse=np.square(weights.reshape(-1,24,12,5).sum(3)).sum(2)
    first=weights[:,:,:15].sum(2)
    return total,fine,coarse,first,s,ok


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
    v,minute,coarse,first,s,ok=fields(ht,hx,mt,mx,end)
    _s,_a,_b,_c,_d,oldok=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    good=oo&ok&oldok
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=dict(full=pack(v,minute,s),first=pack(v,first,s),coarse=pack(v,coarse,s),free=pack(v,minute,s,True))
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(24*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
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
