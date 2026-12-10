"""Audit synchronous versus common-route closure on historical monitor."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json
import numpy as np
from research.token_grammar import meshconfirm_h1_980 as h, meshconfirm_d1_892 as d
from research.trame_parallel.gram_joint_route import parse

def summarize(ht,hx,ts,w):
    grid=ts[:,None]-h.tr.H1*np.arange(w,-1,-1)
    ix=np.minimum(np.searchsorted(ht,grid),len(ht)-1);p=hx[ix,:5]
    ok=(ht[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    p=p[ok];o,hi,lo,c=np.log(p[:,:,:4]).transpose(2,0,1)
    body=(c-o)[:,1:];wl=(np.minimum(o,c)-lo)>(hi-np.maximum(o,c))
    words=(2*(body>0)+wl[:,1:]).astype(int)
    stats=Counter()
    for x in words:
        a,b,pair,joint=parse(list(map(int,x)),w//2)
        stats["repetition_total"]+=bool(a)
        stats["reciprocated_total"]+=bool(b)
        stats["both_at_some_time"]+=bool(a and b)
        stats["both_at_same_time"]+=bool(pair)
        stats["common_route"]+=bool(joint)
        stats["common_later"]+=bool(joint and joint>pair)
        stats["pair_without_common"]+=bool(pair and not joint)
        if a==b:stats["same_closed" if a else "neither"]+=1
        elif a and b:stats["different_positions"]+=1
        else:stats["repetition_only" if a else "reciprocated_only"]+=1
    return dict(n=len(words),**stats)
def run():
    d.check_midnight(1577836800)
    tr=h.tr;root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1)
    t,_=tr.hourly(root,54);day,_=tr.daily_record(root,38)
    assert t["t"].max()<tr.END and day["t"].max()<tr.END
    x=summarize(ht,hx,t["t"]-3*tr.H1,18)
    y=summarize(ht,hx,day["t"]-2*tr.DAY,24)
    assert x["repetition_total"]==13580 and y["repetition_total"]==996
    return dict(source=tr.SOURCE,h1=x,d1=y)
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
