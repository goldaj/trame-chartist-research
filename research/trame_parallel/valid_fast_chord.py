"""Equivalent chord kernel for H1-1021/D1-924; deterministic equality and timing."""
import argparse,json
from hashlib import sha256
from pathlib import Path
from statistics import median
from time import perf_counter
import numpy as np
from research.token_grammar import triscope as tr
from research.trame_parallel.valid_dual_visibility import cuts as graph,words,W
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight

def chord(a):
    h=a.cumsum(axis=1)
    out=np.zeros((len(a),3),dtype=int)
    for k in range(2,a.shape[1]+1):
        r=h[:,:k-1]*k-h[:,k-1,None]*np.arange(1,k)
        lo,hi=r.min(1),r.max(1)
        both=(lo<=0)&(hi>=0)
        for j,c in enumerate((both&((lo!=0)|(hi!=0)),both,(lo<0)&(hi>0))):
            out[(out[:,j]==0)&c,j]=k
    return out

def run(times):
    check_midnight(1577836800)
    w=np.array(np.unravel_index(np.arange(3**W),[3]*W)).T-1
    for k in range(W+1):np.testing.assert_equal(chord(w[:,:k]),graph(w[:,:k]))
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,h=read("H1",f,tr.H1);out={}
    for name,get,lag,n in (("hour",lambda:tr.hourly(Path("."),54),3*tr.H1,43800),("day",lambda:tr.daily_record(Path("."),38),2*tr.DAY,1826)):
        dt,_=get();t=dt["t"];assert len(t)==n and t.max()<tr.END
        a,ok=words(ht,h,t-lag);assert ok.all()
        g=graph(a);c=chord(a);np.testing.assert_equal(g,c)
        out[name]=dict(n=n,arms=3,mismatches=int((g!=c).sum()))
        if times:
            scores={"graph":[],"chord":[]}
            methods=[("graph",graph),("chord",chord)]
            for j in range(3):
                for key,fn in (methods if j%2==0 else methods[::-1]):
                    t=perf_counter(); z=fn(a); scores[key].append(perf_counter()-t)
                    np.testing.assert_equal(z,g)
            out[name]["timing_seconds"]=scores
            out[name]["ratio_medians"]=median(scores["graph"])/median(scores["chord"])
    return out
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--timing",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.timing),sort_keys=True,indent=2))
