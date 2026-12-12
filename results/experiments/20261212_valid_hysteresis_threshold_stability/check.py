import itertools,json
from collections import Counter
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import read
END=1640995200
START=1483228800
H=3600

def compare(t,c):
    horizon=np.array([1,4,12])
    p=np.arange(12,len(t))
    x=np.log(c)
    z=(x[p,None]-x[p[:,None]-horizon])/np.sqrt(horizon)
    ok=t[p]-t[p-12]==12*H
    diff=z-np.roll(z,-1,axis=1)
    v=np.full((len(t),3),np.nan)
    v[p[ok]]=diff[ok]
    return v

def parse(h,d,D,ttl=3):
    have=[0]*3
    age=[-1000000000]*3
    prev=-1
    out=set()
    for hour,r in zip(h,d.tolist()):
        if hour-prev!=1 or not np.isfinite(r[0]):
            have=[0]*3
            age=[-1000000000]*3
        prev=hour
        if not np.isfinite(r[0]): continue
        for k in range(3):
            if abs(r[k])>D:
                have[k]=1 if r[k]>0 else -1
                age[k]=hour
            elif hour-age[k]>ttl:
                have[k]=0
        if have[0]==have[1]==have[2]!=0:
            out.add(int(hour))
            have=[0]*3
            age=[-1000000000]*3
    return out

if __name__=='__main__':
    r=np.array([[2,-1,-1],[-1,2,-1],[-1,-1,2]],float)
    assert parse(np.arange(3),r,1)=={2}
    assert parse([0,1,3],r,1)==set()
    t,a=read('H1',Path('input'),H)
    j=int(np.searchsorted(t,END));t,a=t[:j],a[:j]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    x=compare(t,a[:,3])
    i=int(np.searchsorted(t,START))
    D=float(np.nanmedian(abs(x[:i])))
    assert np.isfinite(D) and D>0
    h=t[i:]//H;d=x[i:];n=len(h)//2
    assert not parse(h,d,D,0)
    # Zero-margin strict order treats exact ties as neutral; clear history for ties in this ablation.
    a0=d.copy()
    a0[(a0==0).any(1)]=np.nan
    assert not parse(h,a0,0)
    result={}
    out={m:parse(h,d,m*D) for m in [.8,1.,1.2]}
    ref=out[1.]
    for m,cut in out.items():
        assert parse(h[:n],compare(t[:i+n],a[:i+n,3])[i:],m*D)=={k for k in cut if k<h[n]}
        near=cut|{k+1 for k in cut}|{k-1 for k in cut}
        result[str(m)]=dict(n=len(cut),years=Counter(datetime.fromtimestamp(k*H,timezone.utc).year for k in cut),
           jaccard=len(cut&ref)/max(len(cut|ref),1),near_ref=len(near&ref)/max(len(ref),1))
    print(json.dumps(dict(hours=len(h),D=D,input_sha=pin,results=result),sort_keys=True))
