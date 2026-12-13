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
    def score(train):
        z=q.copy();z[adj]=np.clip(q[adj]+.5*fit(x,yy,train,sel),0,1)
        return ba(z)
    def ba(z):
        d=z>p
        return float((np.mean(d[y])+np.mean(~d[~y]))/2)
    def pick(mask,n,rng,blocks):
        idx=np.flatnonzero(mask)
        if blocks:
            b=ts[idx]//(14*tr.DAY)
            arr=np.concatenate([idx[b==v] for v in rng.permutation(np.unique(b))])
        else:
            arr=rng.permutation(idx)
        out=np.zeros(len(ts),bool);out[arr[:n]]=1
        assert out.sum()==n and np.all(mask[out])
        return out
    def calculate():
        z={}
        for name,blocks in [('blocks',True),('dates',False)]:
            v=[]
            for j in range(12):
                rng=np.random.default_rng(2026121300+j)
                train=pick(ancient,352,rng,blocks)|pick(short,353,rng,blocks)
                assert train.sum()==705 and np.sum(train&ancient)==352
                v.append(score(train))
            z[name]=dict(min=min(v),median=float(np.median(v)),max=max(v),above_twin=sum(a>ba(q) for a in v),by_seed=v)
        return dict(n=len(t),twin=ba(q),groups=z,**{k:score(v) for k,v in train_sets.items()})
    z=calculate();assert z==calculate()
    print(json.dumps(z,sort_keys=True))
if __name__=="__main__":
    run(None)
