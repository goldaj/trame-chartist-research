"""Measure episode-frequency closure support without forecasting."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.recencyfreq_h1_1020 import words,cuts,W
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight

def episode(a):
    last=np.zeros((len(a),3),dtype=int);cnt=last.copy()
    ii=np.arange(len(a));z=np.zeros(len(a),dtype=int);prev=np.full(len(a),-1)
    for k,j in enumerate(a.T+1,1):
        m=cnt.min(1); old=last.argmin(1)
        dis=(last>0).all(1)&((cnt==m[:,None]).sum(1)==1)&(old!=cnt.argmin(1))
        z[(z==0)&dis&(j==old)]=k
        last[ii,j]=k;cnt[ii,j]+=j!=prev;prev=j
    return z
def compare(a,b):
    return dict(n=len(a),hour=int((a>0).sum()),episode=int((b>0).sum()),same_cut=int(((a==b)&(a>0)).sum()),
        removed=int(((a>0)&(b==0)).sum()),added=int(((a==0)&(b>0)).sum()),
        advanced=int(((b>0)&(b<a)).sum()),delayed=int(((a>0)&(b>a)).sum()))
def run():
    check_midnight(1577836800)
    w=np.array(np.unravel_index(np.arange(3**W),[3]*W)).T-1
    r=compare(cuts(w)[:,0],episode(w))
    assert tuple(r[k] for k in ("hour","episode","advanced","delayed","removed","added"))==(18258,10362,138,774,9738,1842)
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,h=read("H1",f,tr.H1);out={}
    for name,get,lag,n in (("hour",lambda:tr.hourly(Path("."),54),3*tr.H1,43800),("day",lambda:tr.daily_record(Path("."),38),2*tr.DAY,1826)):
        dt,_=get();t=dt["t"]
        assert len(t)==n and t.max()<tr.END
        a,ok=words(ht,h,t-lag);assert ok.all()
        out[name]=compare(cuts(a)[:,0],episode(a))
    return dict(fixture=r,monitor=out)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
