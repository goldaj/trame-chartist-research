"""D1-749: two metrics propose a reciprocal hour echo."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.phasehandoff_d1_748 import daily_fields
PROTOCOL="5a86cccce550e0eaa29dd0f943d0352aff9c2a83"
def pack(a,b,mutual=True,offset=0):
    n,w=a.shape; out=np.zeros((n,5)); rows=np.arange(n)
    for k in range(3,w):
        da=np.round(abs(a[:,:k]-a[:,k,None]),12)
        db=np.round(abs(b[:,:k]-b[:,k,None]),12)
        j=da.argmin(1); rb=db.argmin(1)
        choose=(out[:,0]==0)&(j==rb)
        if mutual:
            back=np.round(abs(b[:,:k+1]-b[rows,j,None]),12)
            back[rows,j]=np.inf
            choose&=back.argmin(1)==k
        out[choose]=np.c_[np.ones(n),np.full(n,(k+1+offset)/24),(k-j)/24,da[rows,j],db[rows,j]][choose]
    return out


def check():
    a=np.array([[0,.8,-.8,.82]]);b=np.array([[0,.75,-.75,.8]])
    z=pack(a,b)
    assert z[0,1]==4/24 and z[0,2]==2/24 and z[0,0]
    assert not pack(a[:,:3],b[:,:3])[0,0]
    np.testing.assert_array_equal(z,pack(np.c_[a,[.8]],np.c_[b,[.75]]))
    a=np.array([[0,-.8,.9,.03]]);b=np.array([[0,-.01,.9,.03]])
    assert not pack(a,b)[0,0] and pack(a,b,False)[0,0]


def fields(t,x,end,steps):
    anchors=end[:,None]-tr.H1*np.arange(24,0,-1)
    times=anchors[:,:,None]+np.arange(0,61,steps)*60
    i=np.minimum(np.searchsorted(t,times),len(t)-1)
    alltimes=(t[i]==times).all((1,2))
    lp=np.log(x[i,3]); start=lp[:,:,:1]; moves=np.round(lp[:,:,1:]-start,12)
    total=np.sum(abs(np.round(np.diff(lp,axis=2),12)),axis=2)
    a=np.divide(moves[:,:,-1],total,out=np.zeros_like(total),where=total>0)
    return a,np.sign(moves).mean(2),alltimes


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
    s,a,b,lo,hi,ok=daily_fields(ht,hx,mt,mx,end)
    _s,_a,prev,_lo,_hi,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    a,b,v=fields(mt,mx,end,1)
    a5,b5,v5=fields(mt,mx,end,5)
    good=oo&ok&op&v&v5
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=dict(full=pack(a,b),coarse=pack(a5,b5),lag=pack(a[:,1:],b[:,:-1],offset=1),no_mutual=pack(a,b,False))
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
