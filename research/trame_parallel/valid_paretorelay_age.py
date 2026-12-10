"""VALID controlled training ages for D1-874."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

from research.token_grammar.paretorelay_d1_874 import make,check

def equal_masks(ts,eligible,recent):
    n=int(recent.sum())
    pool=np.flatnonzero(eligible)
    early=np.flatnonzero(eligible&~recent)
    assert len(early)>=n>0 and len(pool[1::2])>=n
    a=early[np.linspace(0,len(early)-1,n,dtype=int)]
    result={}
    for k,j in (("old_equal",a),("phase_even",pool[::2][:n]),("phase_odd",pool[1::2][:n])):
        assert len(np.unique(j))==n and ts[j].max()<np.datetime64("2017").astype("datetime64[s]").astype(int)
        m=np.zeros(len(ts),bool);m[j]=True
        assert np.all(~m|eligible)
        result[k]=m
    assert not (result["phase_even"] & result["phase_odd"]).any()
    return result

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
    mat,complete,active=make(ht,hx,ts-2*tr.DAY);ok=oo&complete
    emb=stamp("2017-01-01")-20*tr.DAY;long=(ts<emb)&ok;short=long&(ts>=stamp("2015-01-01"))
    pp={"base":q.copy()};counts={}
    z=mat["front"]
    assert np.all(z[ok,0]>0)
    masks=equal_masks(ts,long,short)
    for k,m in (("cross",long),("recent_equal",short),*masks.items()):
        pp[k]=q.copy()
        idx=ii[ok[ii]]
        pp[k][ok[ii]]=np.clip(q[ok[ii]]+.5*fit(z,yy,m,idx),0,1)
        counts[k]=int(m.sum())
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(closed_relay=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
