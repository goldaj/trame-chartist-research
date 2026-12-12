import itertools,json
from collections import Counter
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
END=1640995200

def compare(t,c):
    horizon=np.array([1,4,12])
    p=np.arange(12,len(t))
    x=np.log(c)
    z=(x[p,None]-x[p[:,None]-horizon])/np.sqrt(horizon)
    ok=t[p]-t[p-12]==12*H
    diff=z-np.roll(z,-1,axis=1)
    assert not np.any((diff>1e-12).all(1) | (diff<-1e-12).all(1))
    v=np.zeros((len(t),3),dtype=np.int8)
    v[p[ok]]=(diff[ok]>1e-12).astype(np.int8)-(diff[ok]<-1e-12)
    return v

def parse(h,signals,order):
    last=[(0,-10000000)]*3
    boundaries=set()
    for hour,s in zip(h,signals):
        h0=int(hour)
        k=order[h0%3]
        if s[k]:
            last[k]=(int(s[k]),h0)
        if last[0][0]==last[1][0]==last[2][0]!=0 and h0-min(t for _,t in last)<=3:
            boundaries.add(h0)
            last=[(0,-10000000)]*3
    return boundaries

if __name__=='__main__':
    s=np.tile([1,1,1],(5,1))
    assert parse(np.arange(5),s,(0,1,2))=={2}
    assert parse([0,2,4],s[:3],(0,1,2))==set()
    t,a=read("H1",Path("input"),H)
    i,j=np.searchsorted(t,[1483228800,END])
    t,a=t[:j],a[:j]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    v=compare(t,a[:,3])[i:]
    h=t[i:]//H
    n=len(h)//2
    alt=a[:,3].copy()
    alt[i+n:]*=.5
    np.testing.assert_array_equal(compare(t,alt)[i:i+n],v[:n])
    result={}
    for o in itertools.permutations(range(3)):
        cut=parse(h,v,o)
        assert parse(h[:n],v[:n],o)=={k for k in cut if k<h[n]}
        if o==(0,1,2): ref=cut
        near=cut|{k+1 for k in cut}|{k-1 for k in cut}
        result[''.join('ABC'[k] for k in o)]=dict(
            n=len(cut),years=Counter(datetime.fromtimestamp(k*H,timezone.utc).year for k in cut),
            jaccard=len(cut&ref)/len(cut|ref),near_ref=len(near&ref)/len(ref))
    print(json.dumps(dict(hours=len(h),results=result),sort_keys=True))
