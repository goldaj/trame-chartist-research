"""D1-763: nested extremes with strictly counter-nested core."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.phasehandoff_d1_748 import daily_fields
from research.token_grammar.bracketpardon_d1_750 import fields
PROTOCOL="3e2cc43f6f6a5462db1b68f3b30f74e4370fb60d"
def pack(lo,hi,low,high,mode="full"):
    n,w=lo.shape
    out=np.zeros((n,5))
    for k in range(1,w):
        outer=(low[:,k]>low[:,k-1])&(high[:,k]<high[:,k-1])
        inner=(lo[:,k]<lo[:,k-1])&(hi[:,k]>hi[:,k-1])
        if mode=="inverse":
            outer=(low[:,k]<low[:,k-1])&(high[:,k]>high[:,k-1])
            inner=(lo[:,k]>lo[:,k-1])&(hi[:,k]<hi[:,k-1])
        den=high[:,k-1]-low[:,k-1]
        cut=(out[:,0]==0)&outer&(den>0)
        if mode!="envelope":cut&=inner
        den=np.where(den>0,den,1)
        core=hi[:,k]-lo[:,k]-hi[:,k-1]+lo[:,k-1]
        move=((hi[:,k]+lo[:,k])-(hi[:,k-1]+lo[:,k-1]))/2
        out[cut]=np.c_[np.ones(n),np.full(n,(k+1)/24),(high[:,k]-low[:,k])/den,core/den,move/den][cut]
    return out


def check():
    lo=np.array([[4.,3.]]);hi=np.array([[5.,6.]])
    low=np.array([[0.,1.]]);high=np.array([[10.,9.]])
    z=pack(lo,hi,low,high)
    assert z[0,1]==2/24 and z[0,2]==.8 and z[0,3]==.2
    assert not pack(np.array([[4.,4.]]),hi,low,high)[0,0]
    assert pack(np.array([[4.,4.]]),hi,low,high,"envelope")[0,0]
    assert pack(lo[:,::-1],hi[:,::-1],low[:,::-1],high[:,::-1],"inverse")[0,0]
    np.testing.assert_array_equal(z,pack(np.c_[lo,[4.]],np.c_[hi,[5.]],np.c_[low,[0.]],np.c_[high,[10.]]))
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
    mat=dict(full=pack(*a),coarse=pack(*a5),envelope=pack(*a,"envelope"),inverse=pack(*a,"inverse"))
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
