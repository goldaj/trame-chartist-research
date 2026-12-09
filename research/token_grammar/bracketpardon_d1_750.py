"""D1-750: repair a range bracket via the culprit tail."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.phasehandoff_d1_748 import daily_fields
PROTOCOL="be51b1d423b29c3a8854df0551ed67c629aae7bf"
def pack(lo,hi,low,high,mode="full"):
    n,w=lo.shape; out=np.zeros((n,5)); rows=np.arange(n)
    for k in range(3,w+(mode=="immediate")):
        mask=np.eye(k,dtype=bool)[None,:,:]
        left=np.max(np.where(mask,-np.inf,lo[:,None,:k]),axis=2)
        right=np.min(np.where(mask,np.inf,hi[:,None,:k]),axis=2)
        can=(right>left)
        unique=(can.sum(1)==1)&(hi[:,:k].min(1)<=lo[:,:k].max(1))
        j=can.argmax(1); l=left[rows,j];r=right[rows,j]
        side=np.where(hi[rows,j]<=l,-1,1)
        if mode=="immediate":
            width=r-l; time=k
        else:
            ll=np.maximum(l,lo[:,k]);rr=np.minimum(r,hi[:,k])
            if mode!="no_tail":
                ll=np.maximum(ll,low[rows,j]);rr=np.minimum(rr,high[rows,j])
            width=rr-ll; time=k+1
        ok=unique&(width>0)&(out[:,0]==0)
        ratio=np.divide(width,r-l,out=np.zeros(n),where=(r>l)&(width>0))
        out[ok]=np.c_[np.ones(n),np.full(n,time/24),(time-j-1)/24,ratio,side][ok]
    return out


def check():
    lo=np.array([[0,1,4,1.2]]);hi=np.array([[2,3,5,1.8]])
    low=np.array([[0,1,1.5,1.2]]);high=hi.copy()
    z=pack(lo,hi,low,high)
    assert z[0,1]==4/24 and z[0,2]==1/24 and abs(z[0,3]-.3)<1e-12
    h=hi.copy();h[0,3]=1.4
    assert not pack(lo,h,low,high)[0,0] and pack(lo,h,low,high,"no_tail")[0,0]
    assert pack(lo,hi,low,high,"immediate")[0,1]==3/24
    assert not pack(lo[:,:3],hi[:,:3],low[:,:3],high[:,:3])[0,0]
    np.testing.assert_array_equal(z,pack(np.c_[lo,[4]],np.c_[hi,[9]],np.c_[low,[4]],np.c_[high,[9]]))


def fields(t,x,end,steps):
    anchors=end[:,None]-tr.H1*np.arange(24,0,-1)
    times=anchors[:,:,None]+np.arange(steps,61,steps)*60
    i=np.minimum(np.searchsorted(t,times),len(t)-1)
    correct=(t[i]==times).all((1,2))
    arr=np.sort(np.log(x[i,3]),axis=2)
    k=arr.shape[2]-1
    return (arr[:,:,int(k*.25)],arr[:,:,int(k*.75)],arr[:,:,0],arr[:,:,-1]),correct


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
    a,v=fields(mt,mx,end,1)
    a5,v5=fields(mt,mx,end,5)
    good=oo&ok&op&v&v5
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=dict(full=pack(*a),coarse=pack(*a5),no_tail=pack(*a,"no_tail"),immediate=pack(*a,"immediate"))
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
