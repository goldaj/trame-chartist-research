"""Audit context split thresholds on BTC body amplitude and volume."""
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import json
from collections import Counter
import numpy as np
from research.token_grammar import circlepivot_h1_987 as h,circlepivot_d1_899 as daily

def detect(a,y,z):
    n=len(a)
    up=np.full((n,2),4);low=np.full((n,2),-1)
    first=np.zeros((n,3),dtype=int);gap=np.zeros((n,3),dtype=int)
    k=np.arange(n)
    for i in range(a.shape[1]):
        old=up[k,z[:,i]];bottom=low[k,z[:,i]]
        up[k,z[:,i]]=np.where(y[:,i],np.minimum(old,a[:,i]),old)
        low[k,z[:,i]]=np.where(y[:,i],bottom,np.maximum(bottom,a[:,i]))
        span=low.max(1)-up.min(1)
        local=np.all(low<up,axis=1);complete=np.all((up<4)&(low>=0),axis=1)
        for j,q in enumerate(((span>=0)&local&complete,span>=0,(span>0)&local&complete)):
            new=(first[:,j]==0)&q;first[new,j]=i+1;gap[new,j]=span[new]
    return np.stack((first,gap),axis=-1)

def words(t,rows,end):
    grid=end[:,None]-h.tr.H1*np.arange(10,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    p=p[ok];v=p[:,:,4]
    o,hi,l,c=np.log(p[:,1:,:4]).transpose(2,0,1)
    a=np.digitize(abs(c-o),(0.0015,.003,.006))
    mp=np.maximum(v[:,1:],v[:,:-1])
    y=np.divide(np.diff(v,axis=1),mp,out=np.zeros_like(mp),where=mp>0)>.05
    z=((np.minimum(o,c)-l)>(hi-np.maximum(o,c))).astype(int)
    return a,y,z,ok

def market(t,rows,end):
    a,y,z,ok=words(t,rows,end);q=detect(a,y,z)
    q0=detect(a,y,np.broadcast_to((np.arange(a.shape[1])%2)[None,:],a.shape))
    u,v,w=q[:,:,0].T
    return dict(n=int(ok.sum()),n_total=len(end),main=int((u>0).sum()),plain=int((v>0).sum()),strict=int((w>0).sum()),
            alternate=int((q0[:,0,0]>0).sum()),different_alt=int((u!=q0[:,0,0]).sum()))

def run():
    a=np.array([[0,1,2,3]]);y=np.array([[False,True,False,True]]);z=np.array([[0,0,1,1]])
    assert detect(a,y,z)[0,:,0].tolist()==[4,3,4]
    root=Path(".");f=root/"input";tr=h.tr
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1);a,_=tr.hourly(root,54);b,_=tr.daily_record(root,38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    daily.check_midnight(1577836800)
    return dict(h1=market(ht,hx,a['t']-3*tr.H1),d1=market(ht,hx,b['t']-2*tr.DAY),source=tr.SOURCE)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
