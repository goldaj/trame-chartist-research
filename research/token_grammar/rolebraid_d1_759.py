"""D1-759: extrema and pathway effort exchange roles in successive words."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.phasehandoff_d1_748 import daily_fields
PROTOCOL="6568f3f6ba4a2fa1d4dc4506cb3a736d3d1b2d75"
def pack(x,e,mode="full"):
    n,w=x.shape;res=np.zeros((n,5))
    for k in range(3,w):
        a,b=x[:,k-3:k-1],e[:,k-3:k-1]
        z,y=x[:,k-1:k+1],e[:,k-1:k+1]
        contrast=(a!=b).mean(1)
        hit=(contrast>0)&(res[:,0]==0)&(a!=0).all(1)&(b!=0).all(1)&(z!=0).all(1)&(y!=0).all(1)
        if mode=="repeat":
            hit&=(a==z).all(1)&(b==y).all(1)
        else:
            hit&=(b==z).all(1)
            if mode!="one":hit&=(a==y).all(1)
        res[hit]=np.c_[np.ones(n),np.full(n,(k+1)/24),x[:,k],e[:,k],contrast][hit]
    return res


def check():
    x=np.array([[1,-1,-1,-1]])
    e=np.array([[-1,-1,1,-1]])
    z=pack(x,e)
    assert z[0,1]==4/24 and z[0,4]==.5
    assert not pack(x,e,"repeat")[0,0]
    f=np.array([[-1,-1,-1,1]])
    assert not pack(x,f)[0,0] and pack(x,f,"one")[0,0]
    np.testing.assert_array_equal(z,pack(np.c_[x,[1]],np.c_[e,[1]]))


def fields(t,x,end,steps):
    anchors=end[:,None]-tr.H1*np.arange(24,0,-1)
    times=anchors[:,:,None]+np.arange(0,61,steps)*60
    i=np.minimum(np.searchsorted(t,times),len(t)-1)
    valid=(t[i]==times).all((1,2))
    lp=np.log(x[i,3])
    pos=np.sign(lp[:,:,1:].argmin(2)-lp[:,:,1:].argmax(2))
    amp=abs(np.round(np.diff(lp,axis=2),12))
    h=30//steps
    e=np.sign(np.round(amp[:,:,:h].sum(2)-amp[:,:,h:].sum(2),12))
    return pos,e,valid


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
    mat=dict(full=pack(a,b),coarse=pack(a5,b5),one=pack(a,b,"one"),repeat=pack(a,b,"repeat"))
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
