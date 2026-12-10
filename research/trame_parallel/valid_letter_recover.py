"""Measure compact-prefix recoverability on exact closed candles."""
from hashlib import sha256
from pathlib import Path
from functools import lru_cache
import numpy as np
import json
from research.token_grammar.triscope import H1,DAY,END,SOURCE,files
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
W=8
@lru_cache(maxsize=10)
def table(n,full):
    w=np.array(np.unravel_index(np.arange(3**n),[3]*n)).T-1
    m=np.c_[(w<0).sum(1),(w==0).sum(1),(w>0).sum(1),w@np.arange(1,n+1)]
    if full:m=np.c_[m,(w[:,1:]!=w[:,:-1]).sum(1)]
    _,j,c=np.unique(m,axis=0,return_inverse=True,return_counts=True)
    lo=np.full(len(c),2);hi=np.full(len(c),-2)
    np.minimum.at(lo,j,w[:,2]);np.maximum.at(hi,j,w[:,2])
    return ((lo[j]==hi[j])&(c[j]>1)),c[j]==1
def cuts(a):
    z=np.zeros((len(a),3),dtype=int)
    for k in range(4,a.shape[1]+1):
        ind=(a[:,:k]+1)@(3**np.arange(k-1,-1,-1));x,y=table(k,True);u,_=table(k,False)
        for j,q in enumerate((x[ind],u[ind],y[ind])):z[(z[:,j]==0)&q,j]=k
    return z
def check():
    w=np.array(np.unravel_index(np.arange(3**8),[3]*8)).T-1
    r=cuts(w);a,b,c=r.T
    assert tuple((r>0).sum(0))==(1556,866,5559) and (a!=b).sum()==1596
    np.testing.assert_array_equal(r,cuts(-w))
    for k in range(4,9):np.testing.assert_array_equal(cuts(w[:,:k]),np.where(r<=k,r,0))
def words(t,h,end):
    grid=end[:,None]-H1*np.arange(W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=h[ix,:4]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
    b=np.log(p[ok,:,3]/p[ok,:,0])
    return np.where(np.abs(b)>.001,np.sign(b),0).astype(int),ok
def measure(t,h,end):
    w,ok=words(t,h,end);a,b,c=cuts(w).T
    return dict(n=len(end),coverage=int(ok.sum()),recovers=int((a>0).sum()),without_changes=int((b>0).sum()),whole=int((c>0).sum()),different=int((a!=b).sum()))
def run():
    check();check_midnight(1577836800)
    f=Path('input');assert sha256(files(f,'H1')[0].read_bytes()).hexdigest()==SOURCE
    t,h=read('H1',f,H1);a,_=tr.hourly(Path('.'),54);b,_=tr.daily_record(Path('.'),38)
    assert max(a['t'].max(),b['t'].max())<END
    return dict(h1=measure(t,h,a['t']-3*H1),d1=measure(t,h,b['t']-2*DAY),h1_sha256=SOURCE)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
