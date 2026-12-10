"""Measure geometry boundaries and apportion the stronger in-box control."""
from functools import lru_cache
from itertools import product
from hashlib import sha256
from pathlib import Path
import numpy as np
import json
from research.trame_parallel.valid_synchrodirection import tr,read,words,check_midnight

STEP=((1,0),(0,1),(-1,0),(0,-1),(0,0))
def cross(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def area(p):
    z=sorted(p)
    if len(z)<3:return 0
    def chain(v):
        s=[]
        for q in v:
            while len(s)>1 and cross(s[-2],s[-1],q)<=0:s.pop()
            s.append(q)
        return s[:-1]
    t=chain(z)+chain(reversed(z))
    return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(t,t[1:]+t[:1])))
@lru_cache(maxsize=90000)
def cut(w):
    x=y=e=0;p={(0,0)};l=r=b=t=0;z=[0]*3
    for i,k in enumerate(w,1):
        a,c=STEP[k];x+=a;y+=c
        inside=l<=x<=r and b<=y<=t
        if (x,y) in p:continue
        p.add((x,y));u=area(p)
        for j,q in enumerate(((u-e>=2)&inside,(u>e)&inside,inside)):
            if not z[j] and q:z[j]=i
        l=min(l,x);r=max(r,x);b=min(b,y);t=max(t,y);e=u
    return tuple(z)
def market(t,h,end):
    a,good=words(t,h,end)
    w=np.array([0,2,1,3,4])[a]
    q=np.array([cut(tuple(row)) for row in w]);u,v,z=q.T
    return dict(n=len(end),coverage=int(good.sum()),hidden=int((u>0).sum()),positive=int((v>0).sum()),inside=int((z>0).sum()),different_from_inside=int((u!=z).sum()),different_from_positive=int((u!=v).sum()),inside_only=int(((u==0)&(z>0)).sum()))
def run():
    check_midnight(1577836800)
    w=np.array([cut(row) for row in product(range(4),repeat=7)])
    assert ((w[:,0]>0).sum(),(w[:,1]>0).sum(),(w[:,0]!=w[:,2]).sum())==(3032,10480,7816)
    assert ((w[:,1]==0)&(w[:,0]>0)).sum()==0
    f=Path('input');assert sha256(tr.files(f,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    t,h=read('H1',f,tr.H1);a,_=tr.hourly(Path('.'),54);b,_=tr.daily_record(Path('.'),38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    return dict(h1=market(t,h,a['t']-3*tr.H1),d1=market(t,h,b['t']-2*tr.DAY),h1_sha256=tr.SOURCE,synthetic_different=int((w[:,0]!=w[:,2]).sum()))
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
