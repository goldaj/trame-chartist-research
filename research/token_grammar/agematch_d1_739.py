"""D1-739: age and sample count ablation with fixed ANAGRAMCUT."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="9f465b709b8928e5ace076b0f5a635e8fa533d24"
from research.token_grammar.anagramcut_d1_732 import pack,check,daily_fields
def uniform(mask,n):
    ii=np.flatnonzero(mask)
    assert 0<n<=len(ii)
    ix=ii[((np.arange(n)*2+1)*len(ii))//(2*n)]
    assert len(np.unique(ix))==n
    out=np.zeros(len(mask),bool);out[ix]=True
    return out


def check_uniform():
    m=np.array([0,1,1,0,1,1],bool)
    np.testing.assert_array_equal(uniform(m,4),m)
    assert np.flatnonzero(uniform(m,2)).tolist()==[2,5]


def run(out):
    check();check_uniform();root=Path(".");f=root/"input"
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
    s,a,b,ok=daily_fields(ht,hx,mt,mx,end)
    _s,_a,prev,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    good=oo&ok&op
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];sel=ii[adj];pp={"base":q.copy()}
    assert (short.sum(),rich.sum(),adj.sum())==(705,1433,1826)
    ancient=rich&~short
    mix=uniform(ancient,352)|uniform(short,353)
    train_sets=dict(short=short,full=rich,old_only=uniform(ancient,705),blend=mix,uniform=uniform(rich,705))
    x=pack(b)
    for k,train in train_sets.items():
        pp[k]=q.copy();pp[k][adj]=np.clip(q[adj]+.5*fit(x,yy,train,sel),0,1)
    first=dict(base=q,cross=pp["blend"],short=pp["short"],old_only=pp["old_only"],uniform=pp["uniform"])
    second=dict(base=q,cross=pp["full"],blend=pp["blend"])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,
      subsets={k:dict(n=int(v.sum()),pre2015=int((v&ancient).sum()),closed=int((v&(x[:,0]>0)).sum())) for k,v in train_sets.items()},
      equal_count=summary(t,y,p,first),all_vs_blend=summary(t,y,p,second))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
