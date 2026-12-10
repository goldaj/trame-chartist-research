"""Exact integer constraints and redundancy in PHASECANCEL."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import phasecancel_d1_863 as pc
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read


def reduce(r):
    n=len(r);k0=np.zeros(n,int); net=np.zeros(n,int)
    for k in (6,9,12):
        s=r[:,:k]
        odd=s[:,::2].sum(1);even=s[:,1::2].sum(1)
        p=np.stack([s[:,j::3].sum(1) for j in range(3)],1)
        total=odd+even
        signal=abs(odd-even)>abs(total)
        np.testing.assert_array_equal(signal,odd*even<0)
        z=(np.ptp(p,axis=1)==0)&signal
        if k==6:assert (total[z]==0).all()
        take=(k0==0)&z;k0[take]=k;net[take]=total[take]
    return k0,net


def stats(r):
    k,net=reduce(r)
    p=pc.fields(r)["full"]
    np.testing.assert_array_equal(p[:,1]*12,k)
    np.testing.assert_allclose(p[:,2]*np.maximum(k,1),net,atol=1e-14)
    assert (p[:,7]==0).all()
    return np.bincount(k*3+np.sign(net)+1,minlength=39).reshape(13,3)


def main():
    fake=np.zeros((13,3),int)
    for i in range(0,3**12,8192):
        r=((np.arange(i,min(3**12,i+8192))[:,None]//3**np.arange(12))%3)-1
        fake+=stats(r)
    assert fake[9,[0,2]].sum()>0 and fake[12,[0,2]].sum()>0
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,raw=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    end=np.arange(stamp("2017-01-01"),stamp("2022-01-01"),tr.DAY)-2*tr.DAY
    want=end[:,None]-tr.H1*np.arange(23,-1,-1)
    j=np.minimum(np.searchsorted(ts,want),len(ts)-1)
    z=raw[j].reshape(len(end),12,2,5)
    v=(ts[j]==want).all(1)&np.isfinite(z).all((1,2,3))&(z[:,:,0,0]>0).all(1)
    q=z[v,:,1,3]/z[v,:,0,0];r=np.where(q<.9988,-1,np.where(q>1.0012,1,0))
    real=stats(r)
    assert len(r)==1826 and real[1:].sum()==155
    ids=(0,6,9,12)
    print(json.dumps(dict(columns=["down","flat","up"],synthetic={k:fake[k].tolist() for k in ids},
                historical={k:real[k].tolist() for k in ids},source_sha256=tr.SOURCE,labels_loaded=False),indent=2))


if __name__=="__main__":
    main()
