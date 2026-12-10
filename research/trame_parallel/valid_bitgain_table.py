"""Exact bounded lookup for GRAM BITGAIN; no directional labels."""
from hashlib import sha256
from pathlib import Path
from itertools import product
import sys,time,json
import numpy as np
from research.token_grammar.wickchoir import read
from research.token_grammar import triscope as tr
from research.trame_parallel.gram_bitgain import scan

def table():
    vals=[]
    for xs in product((-1,1),repeat=12):
        c,_,_=scan(xs)
        vals.append(c[0] if c else 0)
    return np.array(vals,np.int8)

def fast(z,t):
    assert z.shape[1]<=12
    active=z!=0;rank=active.cumsum(1)
    bits=(((z>0).astype(np.int32))<<np.clip(12-rank,0,12)).sum(1)
    target=t[bits]
    a=(rank==target[:,None])&active&(target[:,None]>0)
    return np.where(a.any(1),a.argmax(1)+1,0)

def slow(z):
    out=[]
    for x in z:
        a,_,_=scan(x.tolist())
        out.append(a[0] if a else 0)
    return np.array(out)

def run():
    start=time.perf_counter();t=table();a=time.perf_counter()-start
    rng=np.random.default_rng(20261210)
    r=rng.integers(-1,2,(30000,12))
    np.testing.assert_array_equal(fast(r,t),slow(r))
    np.testing.assert_array_equal(fast(r[:4096,:7],t),slow(r[:4096,:7]))
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,raw=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    end=np.arange(stamp("2017-01-01"),stamp("2022-01-01"),tr.H1)-3*tr.H1
    assert len(end)==43824  # nominal 5-year grid includes leap day
    grid=end[:,None]-np.arange(11,-1,-1)*tr.H1
    ix=np.minimum(np.searchsorted(ts,grid),len(ts)-1)
    ok=(ts[ix]==grid).all(1)&np.isfinite(raw[ix]).all((1,2))
    q=raw[ix[ok]]
    z=np.sign(q[:,:,3]-q[:,:,0]).astype(np.int8)
    start=time.perf_counter();s=slow(z);b=time.perf_counter()-start
    start=time.perf_counter();u=fast(z,t);c=time.perf_counter()-start
    np.testing.assert_array_equal(s,u)
    print(f"build={a:.6f}s direct={b:.6f}s table={c:.6f}s",file=sys.stderr)
    print(json.dumps({"table_rows":len(t),"table_sha256":sha256(t.tobytes()).hexdigest(),
                      "synthetic_windows":len(r),"nominal_historical_windows":len(end),"matched_historical_windows":len(z),
                      "emissions":int((u>0).sum()),"length_counts":np.bincount(u,minlength=13).tolist(),
                      "h1_sha256":tr.SOURCE,"no_labels_loaded":True},indent=2,sort_keys=True))
if __name__=="__main__":run()
