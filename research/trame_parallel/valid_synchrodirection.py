"""Measure forward, reverse and bilateral synchronization on closed bodies."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import json
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight
MAP=np.array([[1,2,0],[2,0,1],[0,0,2],[0,1,1],[0,1,2]])
W=7
def cuts(w):
    f=np.tile([0,1,2],(len(w),1));r=f.copy();k=np.arange(len(w))[:,None]
    stop=np.zeros((len(w),3),dtype=int)
    for i,step in enumerate(w.T,1):
        m=MAP[step]
        f=m[k,f];r=r[k,m]
        a=(f[:,0,None]==f[:,1:]).all(1);b=(r[:,0,None]==r[:,1:]).all(1)
        for j,q in enumerate((a&~b,b&~a,a&b)):
            stop[q&(stop[:,j]==0),j]=i
    return stop
def words(t,h,end):
    grid=end[:,None]-tr.H1*np.arange(W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=h[ix,:4]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
    body=np.log(p[ok,:,3]/p[ok,:,0])
    w=((body<0)+2*(np.abs(body)>=.003)).astype(int)
    w[body==0]=4
    return w,ok
def check():
    w=np.array(np.unravel_index(np.arange(4**7),[4]*7)).T
    r=cuts(w);a,b,c=r.T
    assert tuple((r>0).sum(0))==(4956,4956,6126) and (a!=b).sum()==9912
    for i in range(1,W+1):np.testing.assert_array_equal(cuts(w[:,:i]),np.where(r<=i,r,0))
    assert cuts(np.array([[3,2],[2,3],[4,4]])).tolist()==[[2,0,0],[0,2,0],[0,0,0]]
def measure(t,h,end):
    w,ok=words(t,h,end);a,b,c=cuts(w).T
    return dict(n=len(end),ok=int(ok.sum()),forward=int((a>0).sum()),reverse=int((b>0).sum()),bilateral=int((c>0).sum()),different=int((a!=b).sum()),forward_at_2=int((a==2).sum()),neutral_letters=int((w==4).sum()))
def run():
    check();check_midnight(1577836800)
    root=Path('input');assert sha256(tr.files(root,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    t,h=read('H1',root,tr.H1);a,_=tr.hourly(Path('.'),54);b,_=tr.daily_record(Path('.'),38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    return dict(h1=measure(t,h,a['t']-3*tr.H1),d1=measure(t,h,b['t']-2*tr.DAY),h1_sha256=tr.SOURCE)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
