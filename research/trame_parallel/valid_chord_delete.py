"""Vectorized chord stability under deletion of internal points, without refit."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.trame_parallel.valid_dual_visibility import words,W
from research.trame_parallel.valid_fast_chord import chord
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight

def cuts(a):
    h=a.cumsum(1)
    out=np.zeros((len(a),6),int)
    for k in range(2,a.shape[1]+1):
        r=h[:,:k-1]*k-h[:,k-1,None]*np.arange(1,k)
        p=(r>0).sum(1);m=(r<0).sum(1);z=(k-1)-m-p
        vals=(np.minimum(np.minimum(p+z,m+z),p+m),np.minimum(p,m))
        for arm,b in enumerate(vals):
            for d in range(3):
                j=3*arm+d
                out[(out[:,j]==0)&(b>d),j]=k
    return out

def compare(z):
    end=(z>0)
    n=len(z);delayed=[];lost=[]
    for i in range(6):
        base=z[:,0 if i<3 else 3]
        assert np.all((z[:,i]==0)|((base>0)&(base<=z[:,i])))
        delayed.append(int((z[:,i]>base).sum()))
        lost.append(int(((z[:,i]==0)&(base>0)).sum()))
    return dict(n=n,closures=end.sum(0).tolist(),delayed=delayed,lost=lost)
def check():
    w=np.array(np.unravel_index(np.arange(3**W),[3]*W)).T-1
    z=cuts(w);r=compare(z)
    assert r["closures"]==[6372,5342,3114,6238,4342,1744]
    np.testing.assert_equal(z[:,[0,3]],chord(w)[:,[0,2]])
    for k in range(W+1):np.testing.assert_equal(cuts(w[:,:k]),np.where(z<=k,z,0))
    return r
def run():
    r=check();check_midnight(1577836800)
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,h=read("H1",f,tr.H1);out={}
    for name,get,lag,n in (("hour",lambda:tr.hourly(Path("."),54),3*tr.H1,43800),("day",lambda:tr.daily_record(Path("."),38),2*tr.DAY,1826)):
        dt,_=get();t=dt["t"];assert len(t)==n and t.max()<tr.END
        a,ok=words(ht,h,t-lag);assert ok.all()
        z=cuts(a);np.testing.assert_equal(z[:,[0,3]],chord(a)[:,[0,2]])
        out[name]=compare(z)
    return dict(fixture=r,monitor=out)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
