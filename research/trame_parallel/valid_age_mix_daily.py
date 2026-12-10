"""VALID fixed-size historical training mixtures."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar import youngsquare_d1_879 as young, chronopivot_d1_880 as chrono
def masks(long,short):
    m0=np.flatnonzero(long&~short);m1=np.flatnonzero(short)
    n=len(m1);assert n==711 and len(m0)>=n
    result={}
    for pct in (0,25,50,75,100):
        a=n*pct//100
        sel=lambda z,k:z[np.linspace(0,len(z)-1,k,dtype=int)] if k else np.array([],int)
        j=np.r_[sel(m0,a),sel(m1,n-a)]
        assert len(np.unique(j))==n
        z=np.zeros(len(long),bool);z[j]=True
        assert np.all(~z|long)
        result["older_"+str(pct)]=z
    return result

def run(out):
    young.local_check();chrono.check()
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
    out.mkdir(parents=True,exist_ok=True)
    obj={}
    for name,f in (("young",young.make),("chrono",chrono.make)):
        mat,complete,_=f(ht,hx,ts-2*tr.DAY)
        ok=oo&complete
        emb=stamp("2017-01-01")-20*tr.DAY
        long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
        pp={"base":q.copy()}; z=mat["front"];m=ok[ii];idx=ii[m]
        for k,r in (("cross",long),*masks(long,short).items()):
            pp[k]=q.copy();pp[k][m]=np.clip(q[m]+.5*fit(z,yy,r,idx),0,1)
        obj[name]=summary(t,y,p,pp)
        np.savez_compressed(out/(name+".npz"),t=t,y=y,prior=p,**pp)
    (out/"metrics.json").write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")

if __name__=="__main__":run(Path(sys.argv[1]))
