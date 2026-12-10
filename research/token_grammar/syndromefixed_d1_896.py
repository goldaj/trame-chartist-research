"""D1-896: isolate syndrome edits without refitting."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit

PROTOCOL="D1-896-preregistered"

from research.token_grammar.syndrome_d1_895 import check, make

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
    natural=mat["front"];permuted=mat["perm"]
    common=(natural[:,-4]>0)&(permuted[:,-4]>0)
    duration=natural.copy();duration[common,-4]=permuted[common,-4]
    fields=natural.copy();fields[common,-3:]=permuted[common,-3:]
    assert np.array_equal(natural[:,:-4],permuted[:,:-4])
    variants=dict(front=natural,perm=permuted,duration=duration,fields=fields,absence=mat["simple"])
    pp={"base":q.copy()};counts={}
    for name,z in variants.items():
        counts[name]=int((z[ii,-4]>0).sum())
    for label,train in (("long",long),("short",short)):
        zz=np.vstack(list(variants.values()))
        ee=np.concatenate([ii+k*len(ts) for k in range(len(variants))])
        mask=np.r_[train,np.zeros((len(variants)-1)*len(ts),dtype=bool)]
        outvals=fit(zz,np.tile(yy,len(variants)),mask,ee).reshape(len(variants),len(t))
        for (name,_),delta in zip(variants.items(),outvals):
            pp[name+"_"+label]=np.clip(q+.5*delta,0,1)
        none=(natural[ii,-4]==0)&(permuted[ii,-4]==0)
        np.testing.assert_array_equal(pp["front_"+label][none],pp["perm_"+label][none])
    pp["cross"]=pp.pop("front_long")
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),closures_by_arm={k:int((v[ii,-4]>0).sum()) for k,v in mat.items()},closures=int((ok&active)[ii].sum()),h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(ok[ii].sum()),counts=counts,n_long=int(long.sum()),n_short=int(short.sum()),pooled=summary(t,y,p,pp))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
