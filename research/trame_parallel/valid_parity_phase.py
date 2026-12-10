"""Root-controlled phase sensitivity on already closed windows."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import dualparity_h1_981 as h, dualparity_d1_893 as d

def stat(ht,hx,ts,mod):
    w=mod.W;grid=ts[:,None]-h.tr.H1*np.arange(w+1,-1,-1)
    ix=np.minimum(np.searchsorted(ht,grid),len(ht)-1);p=hx[ix,:5]
    ok=(ht[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    p=p[ok];o,hi,lo,c=np.log(p[:,:,:4]).transpose(2,0,1)
    a=((c-o)[:,2:]>0).astype(int);b=(np.diff(p[:,:,4],axis=1)[:,1:]>0).astype(int)
    f,state=mod.parse(a,b);even=(state[:,:2]==0).all(1)
    x=a[even];y=b[even];s0=state[even]
    first=np.stack([mod.parse(np.roll(x,i,axis=1),np.roll(y,i,axis=1))[0]["dual"][:,0] for i in range(w)])
    np.testing.assert_array_equal(mod.parse(np.roll(x,1,axis=1),np.roll(y,1,axis=1))[1],s0)
    changed=(first!=first[0]).any(0);mixed=(first==0).any(0)&(first>0).any(0)
    return dict(n=len(a),even=int(even.sum()),actual_closes=int((f["dual"][:,0]>0).sum()),
            noninvariant=int(changed.sum()),mixed=int(mixed.sum()),
            noninvariance_with_all_rotations_closed=int((changed&~mixed).sum()))
def run():
    d.check_midnight(1577836800)
    tr=h.tr;root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1)
    t,_=tr.hourly(root,54);day,_=tr.daily_record(root,38)
    assert t["t"].max()<tr.END and day["t"].max()<tr.END
    x=stat(ht,hx,t["t"]-3*tr.H1,h);y=stat(ht,hx,day["t"]-2*tr.DAY,d)
    assert x["actual_closes"]==22776 and y["actual_closes"]==1160
    return dict(source=tr.SOURCE,h1=x,d1=y)
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
