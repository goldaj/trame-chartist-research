"""Audit simultaneous first passage of four overlapping parsers."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import json
from research.trame_parallel.valid_synchrodirection import tr,read,words,check_midnight

def cuts(a):
    s=np.zeros((len(a),4),dtype=int);since=s.copy();direction=s.copy()
    o=np.zeros((len(a),2),dtype=int)
    for k,j in enumerate(a.T,1):
        m=min(k,4)
        s[:,:m]+=j[:,None]*(since[:,:m]==0)
        e=(since==0)&(np.abs(s)>=3)
        since[e]=k;direction[e]=np.sign(s[e])
        for sign in (-1,1):
            same=direction==sign
            for i,z in enumerate(((same&(since==k)).sum(1)>=2,same.sum(1)>=2)):
                o[(o[:,i]==0)&z,i]=k
    return np.c_[o,since[:,0]]
def check():
    w=np.array(np.unravel_index(np.arange(4**7),[4]*7)).T
    a=np.array([-2,-1,1,2])[w];c=cuts(a);u,v,_=c.T
    assert tuple((c>0).sum(0))==(9628,13610,14070) and (u>v).sum()==736
    np.testing.assert_array_equal(c,cuts(-a))
    for k in range(1,8):np.testing.assert_array_equal(cuts(a[:,:k]),np.where(c<=k,c,0))
def market(t,h,end):
    a,good=words(t,h,end)
    z=np.array([1,-1,2,-2,0])[a]
    u,v,f=cuts(z).T
    return dict(n=len(end),coverage=int(good.sum()),phase=int((u>0).sum()),latched=int((v>0).sum()),first=int((f>0).sum()),delayed=int((u>v).sum()),suppressed=int(((u==0)&(v>0)).sum()))
def run():
    check();check_midnight(1577836800)
    f=Path('input');assert sha256(tr.files(f,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    t,h=read('H1',f,tr.H1);a,_=tr.hourly(Path('.'),54);b,_=tr.daily_record(Path('.'),38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    return dict(h1=market(t,h,a['t']-3*tr.H1),d1=market(t,h,b['t']-2*tr.DAY),h1_sha256=tr.SOURCE)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
