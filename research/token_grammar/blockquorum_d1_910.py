"""D1-910: minute first passage quorum retaining unresolved paths."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-910-preregistered"

from research.trame_parallel.valid_blockdead_market import words,scan as scan_set,fixtures
from research.trame_parallel.valid_blockquorum_market import scan

from research.trame_parallel.valid_midnight_marker import check_midnight

def check():
    check_midnight(1577836800)
    fixtures()
    w=np.array([[-1,0,1,1,-1,0,-1,1,-1,1,-1,1]])
    q=scan(w)
    assert q[0,:,0].tolist()==[0,1,0]
    np.testing.assert_array_equal(q,scan(w.reshape(-1,3,4)[:,:,::-1].reshape(-1,12)))

def make(t,rows,end):
    w,ok=words(t,rows,end)
    z=scan(w);i=np.arange(len(w))
    cur=w.cumsum(1);cnt=(w!=0).cumsum(1);sq=w.reshape(-1,3,4).sum(2)
    m=np.c_[np.ones(len(w)),cur[:,-1]/12,cnt[:,-1]/12,(w>0).mean(1),sq[:,0]/4,sq[:,1]/4]
    f=np.zeros((len(w),6,4));f[:,:3]=z
    actual=scan_set(w)[:,2];k=actual*4;ix=np.maximum(k-1,0)
    excursion=cur[i,np.maximum((abs(cur)>=2).argmax(1),0)]
    f[:,3]=np.c_[k/12,np.zeros(len(w)),np.sign(excursion),np.ones(len(w))]*(actual>0)[:,None]
    f[:,4,0]=f[:,0,0]
    x={k:np.c_[m,f[:,j]] for j,k in enumerate(("front","conditional","closed","actual","duration","simple"))};out={}
    for k,v in x.items():
        a=np.zeros((len(end),v.shape[1]));a[ok]=v;out[k]=a
    return out,ok,out["front"][:,-4]>0

def run(out):
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    mt,mx=read("M1",f,60)
    mat,complete,active=make(mt,mx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    for name,z in mat.items():
        has=ok&(z[:,0]>0)
        mon=has[ii];counts[name]=int(mon.sum())
        for label,train in (("long",long),("short",short)):
            key=name+"_"+label
            pp[key]=q.copy()
            if (train&has).sum()>=40 and mon.any():pp[key][mon]=np.clip(q[mon]+.5*fit(z,yy,train&has,ii[mon]),0,1)
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,m1_pins=pins,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
