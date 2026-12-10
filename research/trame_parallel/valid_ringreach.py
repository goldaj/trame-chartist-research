"""Measure support for the causal ring connectivity boundary."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import json
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight

def cuts(a):
    n=len(a);i=np.arange(n);v=np.zeros(n,dtype=int);seen=np.ones(n,dtype=int)
    used=np.zeros(n,dtype=int);repeat=np.zeros(n,dtype=bool)
    adj=np.tile((1,2,4,8,16),(n,1));cut=np.zeros(n,dtype=int);ret=cut.copy()
    enough=np.array([k.bit_count()>=4 for k in range(32)])
    for k,j in enumerate(a.T,1):
        u=(v+j)%5;edge=1<<(5*v+u)
        repeat|=(used&edge)>0;used|=edge
        adj[i,v]|=1<<u;seen|=1<<u;v=u
        close=enough[seen]
        ret[(ret==0)&close&(v==0)]=k
        f=adj.copy()
        for p in range(5):f|=((f&(1<<p))>0)*f[:,[p]]
        connected=(((seen[:,None]&np.array([1,2,4,8,16]))==0)|(f==seen[:,None])).all(1)
        cut[(cut==0)&close&~repeat&connected]=k
    return cut,ret

def words(t,h,end):
    grid=end[:,None]-tr.H1*np.arange(5,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=h[ix,:4]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p>0).all((1,2))
    moves=np.log(p[ok,:,3]/p[ok,:,0])
    return np.sign(moves).astype(int)*(1+(np.abs(moves)>=.003)),ok

def measure(t,h,end):
    a,ok=words(t,h,end);u,v=cuts(a);ur,vr=cuts(-a)
    np.testing.assert_array_equal(u,ur);np.testing.assert_array_equal(v,vr)
    for k in range(1,7):
        z,_=cuts(a[:,:k]);np.testing.assert_array_equal(z,np.where(u<=k,u,0))
    return dict(n=len(end),complete=int(ok.sum()),connected=int((u>0).sum()),returned=int((v>0).sum()),different=int((u!=v).sum()),new_only=int(((u>0)&(v==0)).sum()))
def run():
    check_midnight(1577836800)
    root=Path('input');assert sha256(tr.files(root,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    a=np.array(np.unravel_index(np.arange(4**6),[4]*6)).T
    c,r=cuts(np.array([-2,-1,1,2])[a])
    assert ((c>0).sum(),(r>0).sum(),(c!=r).sum())==(1944,1560,696)
    t,h=read('H1',root,tr.H1);a,_=tr.hourly(Path('.'),54);b,_=tr.daily_record(Path('.'),38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    return dict(h1=measure(t,h,a['t']-3*tr.H1),d1=measure(t,h,b['t']-2*tr.DAY),h1_sha256=tr.SOURCE)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
