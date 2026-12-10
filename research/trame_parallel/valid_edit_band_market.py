"""Paired EDIT-ALIGN closure comparison on the locked H1/D1 support."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import json
from research.token_grammar import editalign_h1_977 as h, editalign_d1_889 as d
from research.trame_parallel.gram_edit_band import distance

def band(a,b,step=1):
    n,w=a.shape
    last=np.repeat(np.arange(w+1,dtype=np.int8)[:,None],n,axis=1)
    last[step+1:]=100
    diag=np.zeros((n,w),dtype=np.int8)
    for i in range(1,w+1):
        next_=np.full_like(last,100)
        if i<=step:next_[0]=i
        for j in range(max(1,i-step),min(w,i+step)+1):
            next_[j]=np.minimum(np.minimum(last[j]+1,next_[j-1]+1),last[j-1]+(a[:,i-1]!=b[:,j-1]))
        diag[:,i-1]=next_[i];last=next_
    return diag

def check():
    a=[-1,-1,1,-1,1,-1,1];b=[1,1,-1,-1,1,1,-1]
    aa=np.array([a]);bb=np.array([b])
    np.testing.assert_equal(band(aa,bb)[0],distance(a,b,1))
    np.testing.assert_equal(band(aa,bb,7),h.dist(aa,bb))

def summarize(ht,hx,end,mod):
    w=mod.W;grid=end[:,None]-h.tr.H1*np.arange(w+1,-1,-1)
    ix=np.minimum(np.searchsorted(ht,grid),len(ht)-1);p=hx[ix,:5]
    ok=(ht[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    p=p[ok];a=np.sign(np.round((np.log(p[:,:,3])-np.log(p[:,:,0]))[:,2:],12)).astype(int)
    b=np.sign(np.diff(p[:,:,4],axis=1)[:,1:]).astype(int)
    direct=np.cumsum(a!=b,axis=1)
    def first(z):
        f=(z<direct)&(np.arange(w)[None,:]>=3)
        return (f.argmax(1)+1)*f.any(1)
    f=first(mod.dist(a,b));l=first(band(a,b,1));r=first(band(a,b,2))
    assert np.all((l==0)|((f>0)&(f<=l)))
    return dict(n=len(a),both_at_same_positive=int(((f==l)&(f>0)).sum()),
        both_different_pos=int(((f!=l)&(l>0)).sum()),only_full=int(((f>0)&(l==0)).sum()),
        differences_radius_1=int((f!=l).sum()),differences_radius_2=int((f!=r).sum()))

def run():
    check();d.check_midnight(1577836800)
    tr=h.tr;root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1)
    t,_=tr.hourly(root,54);day,_=tr.daily_record(root,38)
    assert t["t"].max()<tr.END and day["t"].max()<tr.END
    return dict(source=tr.SOURCE,h1=summarize(ht,hx,t["t"]-3*tr.H1,h),
                d1=summarize(ht,hx,day["t"]-2*tr.DAY,d))
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
