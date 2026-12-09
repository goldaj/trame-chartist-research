"""D1-756: novel trigrams composed of two previously documented bigrams."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.phasehandoff_d1_748 import daily_fields
PROTOCOL="85472791122eb63c014c9056eec3d4c7847c76d3"
def pack(w,v,any_new=False):
    n,k=w.shape;out=np.zeros((n,5))
    pairs=9*v[:,:-1]+v[:,1:]
    triples=9*pairs[:,:-1]+v[:,2:]
    for j in range(2,k):
        ab=9*w[:,j-2]+w[:,j-1];bc=9*w[:,j-1]+w[:,j]
        abc=9*ab+w[:,j]
        c=np.minimum((pairs==ab[:,None]).sum(1),(pairs==bc[:,None]).sum(1))
        new=~(triples==abc[:,None]).any(1)
        hit=(out[:,0]==0)&new
        if not any_new:hit&=c>0
        out[hit]=np.c_[np.ones(n),np.full(n,(j+1)/24),c/pairs.shape[1],w[:,j]//3-1,w[:,j]%3-1][hit]
    return out


def check():
    before=np.array([[0,1,1,2]])
    new=np.array([[0,1,2]])
    z=pack(new,before)
    assert z[0,0] and z[0,1]==3/24 and z[0,2]==1/3
    assert not pack(new,new)[0,0]
    assert not pack(new,np.array([[0,0,1,2]]))[0,0]
    assert pack(new,np.array([[0,0,2,2]]),True)[0,0]
    assert not pack(new,np.array([[0,0,2,2]]))[0,0]
    np.testing.assert_array_equal(z,pack(np.c_[new,[1]],before))


def fields(ht,hx,mt,mx,end):
    s,a,b,_,_,ok=daily_fields(ht,hx,mt,mx,end)
    fine=3*(s.astype(int)+1)+np.sign(a+b).astype(int)+1
    r=np.log(mx[:,3])
    start=end[:,None]-tr.H1*np.arange(24,0,-1)
    times=start[:,:,None]+300*np.arange(13)
    j=np.minimum(np.searchsorted(mt,times),len(mt)-1)
    vote=np.sign(np.round(np.diff(r[j],axis=2),12)).sum(2)
    coarse=3*(s.astype(int)+1)+np.sign(vote).astype(int)+1
    return fine,coarse,ok&(mt[j]==times).all((1,2))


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
    a,a5,v=fields(ht,hx,mt,mx,end)
    b,b5,v2=fields(ht,hx,mt,mx,end-tr.DAY)
    older,_older5,v3=fields(ht,hx,mt,mx,end-2*tr.DAY)
    good=oo&v&v2&v3
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    mat=dict(full=pack(a,b),coarse=pack(a5,b5),lag=pack(a,older),free=pack(a,b,True))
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
