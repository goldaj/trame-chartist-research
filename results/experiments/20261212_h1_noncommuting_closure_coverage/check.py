import json
from collections import Counter,defaultdict
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from research.token_grammar.wickchoir import read

V=((1,0),(-1,0),(0,1),(0,-1))
def tokenize(seq):
    x=y=s=0
    bag=[0]*4
    stack=[]
    for i,k in enumerate(seq):
        if k<0:
            ev=('reset',)
        else:
            dx,dy=V[k]
            s+=x*dy-y*dx
            x+=dx
            y+=dy
            bag[k]+=1
            if stack and stack[-1]==(k^1):
                stack.pop()
            else:
                stack.append(k)
            if x==0 and y==0:
                ev=('closed',s,tuple(bag),len(stack))
            elif sum(bag)==20:
                ev=('expired',)
            else:
                continue
        yield i,ev
        x=y=s=0
        bag=[0]*4
        stack=[]

def letters(t,a):
    jump=np.full(len(t),np.nan)
    with np.errstate(divide='ignore',invalid='ignore'):
        jump[1:]=np.diff(np.log(a[:,4]))
    jump[~np.isfinite(jump)]=np.nan
    jump[1:][np.diff(t)!=3600]=np.nan
    body=np.where(a[:,4]>0,np.log(a[:,3]/a[:,0]),np.nan)
    body[1:][np.diff(t)!=3600]=np.nan
    v=np.c_[body,jump]
    scale=np.median(sliding_window_view(abs(v),24,axis=0)[:-1],axis=2)
    with np.errstate(divide='ignore',invalid='ignore'):
        z=v[24:]/scale
    p,q=z.T
    ok=np.isfinite(z).all(axis=1)&(abs(abs(p)-abs(q))>1e-12)
    out=np.full(len(t),-1)
    out[24:]=np.where(ok,np.where(abs(p)>abs(q),(p<0).astype(int),2+(q<0)), -1)
    return out

if __name__=='__main__':
    assert list(tokenize([0,2,1,3]))==[(3,('closed',2,(1,1,1,1),4))]
    assert list(tokenize([0,1,2,-1]))[-1]==(3,('reset',))
    folder=Path("input")
    t,a=read("H1",folder,3600)
    assert (t<=1640995200).all()
    z=letters(t,a)
    i=np.searchsorted(t,1483228800)
    j=np.searchsorted(t,1640995200)
    h=i+(j-i)//2
    altered=a.copy()
    altered[h:,4]*=2
    assert np.array_equal(letters(t,altered)[:h],z[:h])
    assert list(tokenize(z[i:h]))==[(k,e) for k,e in tokenize(z[i:j]) if i+k<h]
    d=defaultdict(Counter)
    g=defaultdict(Counter)
    for k in range(i,j):
        d[datetime.fromtimestamp(int(t[k]),timezone.utc).year]['hours']+=1
    for k,e in tokenize(z[i:j]):
        yr=datetime.fromtimestamp(int(t[i+k]),timezone.utc).year
        d[yr][e[0]]+=1
        if e[0]=='closed':
            _,area,bag,n=e
            assert bag[0]==bag[1] and bag[2]==bag[3]
            g[(area,bag)][(yr,n)]+=1
            if area==0 and n: d[yr]['zero_area_nonzero_residue']+=1
    amb=[v for v in g.values() if len({n for y,n in v})>1]
    result=dict(years=d,classes=len(g),ambiguous=len(amb),
        occurrences_ambiguous=sum(sum(v.values()) for v in amb),
        ambiguous_multiyear=sum(len({y for y,n in v})>1 for v in amb),
        input_hash=sha256(t[:j].astype('<i8').tobytes()+a[:j].astype('<f8').tobytes()).hexdigest())
    print(json.dumps(result,sort_keys=True))
