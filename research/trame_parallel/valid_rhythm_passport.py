"""Audit ordered persistence of a shared rate on BTC."""
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import json
from collections import Counter
import numpy as np
from research.token_grammar import circlepivot_h1_987 as h,circlepivot_d1_899 as daily

def detect(x,y):
    K=((1,2),(1,3),(2,3),(1,4),(3,4),(1,5),(2,5),(3,5),(4,5))
    a=x.cumsum(1);b=y.cumsum(1);n=np.arange(1,x.shape[1]+1)[None,:]
    u,v=np.minimum(a,b),np.maximum(a,b)
    dd=np.zeros_like(a);pp=np.zeros_like(a);mm=np.zeros_like(a)
    for k,(p,d) in enumerate(K):
        mm|=((u*d<p*n)&(p*n<v*d)).astype(int)<<k
    last=np.c_[np.zeros(len(x),dtype=int),mm[:,:-1]]
    comp=mm&last;same=(mm&-mm)==(last&-last)
    masks=[comp>0,(mm>0)&(last>0),(comp>0)&same,(comp>0)&~same]
    for k,(p,d) in enumerate(K):
        z=(dd==0)&((comp&(1<<k))!=0)
        dd[z]=d;pp[z]=p
    out=[]
    k=np.arange(len(x))
    for m in masks:
        m=m&(n>=4);j=m.argmax(1);z=m.any(1)
        out.append(np.c_[(j+1)*z,dd[k,j]*z,pp[k,j]*z])
    return np.stack(out,axis=1)

def market(t,rows,end):
    grid=end[:,None]-h.tr.H1*np.arange(10,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    p=p[ok];v=p[:,:,4]
    b=abs(np.log(p[:,1:,3])-np.log(p[:,1:,0]))>.0015
    vv=np.maximum(v[:,1:],v[:,:-1]);j=np.divide(abs(np.diff(v,axis=1)),vv,out=np.zeros_like(vv),where=vv>0)>.05
    e=detect(b,j);z=e[:,0,0]
    assert np.all((e[:,1,0]>0)|(z==0))
    return dict(n=len(z),common=int((z>0).sum()),any=int((e[:,1,0]>0).sum()),strict_same=int((e[:,2,0]>0).sum()),
            nonminimal=int((e[:,3,0]>0).sum()),changed_any=int((z!=e[:,1,0]).sum()),changed_strict=int((z!=e[:,2,0]).sum()),
            main_denominators={str(d):int((e[:,0,1]==d).sum()) for d in range(2,6)})

def run():
    x=np.zeros((1,8),dtype=int);y=np.array([[0,0,0,0,0,1,1,0]])
    assert detect(x,y)[0,0,0]==8 and detect(x,y)[0,2,0]==0
    root=Path(".");f=root/"input";tr=h.tr
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1);a,_=tr.hourly(root,54);b,_=tr.daily_record(root,38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    daily.check_midnight(1577836800)
    return dict(h1=market(ht,hx,a['t']-3*tr.H1),d1=market(ht,hx,b['t']-2*tr.DAY),source=tr.SOURCE)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
