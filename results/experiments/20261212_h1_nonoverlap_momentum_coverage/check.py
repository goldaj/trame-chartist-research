import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import read,bars
from research.token_grammar import triscope as tr
H=3600
DAY=24*H
START=1483228800
END=1640995200

def first(close_map,t):
    for hour in (4,8,12):
        e=t+hour*H
        if e not in close_map:return None
        if close_map[e]:return e,close_map[e]
    return None

def events(t,a):
    h,b=bars(t,a,4*H,H);d,c=bars(t,a,DAY,H)
    bodies={u:int(np.sign(x[3]-x[0])) for u,x in zip(h,b)}
    states=[];s=0;last=0
    for i in range(20,len(d)):
        t0=int(d[i])
        if t0-last!=DAY:s=0
        last=t0
        if d[i]-d[i-20]!=20*DAY:s=0;continue
        sign=int(np.sign(c[i,3]-c[i-20,3]))
        if not sign:continue
        if s and s!=sign:
           states.append((t0,sign,bodies.get(t0),first(bodies,t0)))
        s=sign
    return states

if __name__=='__main__':
    assert first({4*H:0,8*H:-1},0)==(8*H,-1)
    assert first({8*H:1},0) is None
    assert first({4*H:0,8*H:0,12*H:-1},0)==(12*H,-1)
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    e=events(t,a)
    half=len(t)//2
    partial=events(t[:half],a[:half])
    assert [z for z in e if z[0]+12*H<t[half]]==[z for z in partial if z[0]+12*H<t[half]]
    z=[(d,s,n,f) for d,s,n,f in e if START<=d<END]
    common=[(d,s,n,f) for d,s,n,f in z if f is not None and n]
    marks=np.array([f[0] for _,_,_,f in z if f is not None])
    d,ref=tr.hourly(Path('.'),54)
    assert ref=='b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381'
    end,y,prior,q=(d[k] for k in ('t','y','prior','cut'))
    assert len(y)==43800 and y.dtype==bool and end.max()<END
    k=np.searchsorted(t,end)
    assert np.array_equal(t[k-1],end-H) and np.array_equal(t[k],end)
    assert np.array_equal(a[k,3]>a[k-1,3],y)
    origin=end-H;hit=(q>prior)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    prev=np.searchsorted(marks,origin,side='right')-1
    run={}
    for hours in (0,4,12):
        mask=(prev>=0)&(origin-marks[np.maximum(prev,0)]<=hours*H)
        run[hours]=dict(covered=int(mask.sum()),errors=int((mask&~hit).sum()),upper=float(w@(hit|mask)))
    print(json.dumps(dict(baseline=float(w@hit),n=len(y),cases=len(z),
        closed=len(marks),common=len(common),changed=sum(old!=new[1] for _,_,old,new in common),
        confirms=sum(s==f[1] for _,s,_,f in z if f is not None),runs=run),sort_keys=True))
