"""Paired weekly and fortnightly uncertainty for signed WORLD, no model fit."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_joint_decision import best
from research.trame_parallel.world_announcement_oracle import WRAP
from research.trame_parallel.world_signed_coupling import CAT,group,joint

def batch(v,sel):
    x,y=v[0][sel],v[2][sel]
    a,b=group(x),group(y)
    fs=[v[k][sel] for k in (1,3,4)]
    for theta in (0,.1):
        p=joint(a,b,theta)/(a[:,:,None]*b[:,None,:])
        r=(x[:,:,None]*y[:,None,:]*p[:,CAT[:,None],CAT[None,:]]).reshape(-1,900)
        np.testing.assert_allclose(r.sum(1),1.,atol=1e-12)
        yield np.concatenate([best([o[i:i+128] for o in [r,*fs]],20)[1] for i in range(0,len(r),128)])

def audit(paths):
    result={}
    for (name,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d["t"].astype("datetime64[s]")
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64("2022-01-01")
            frames=[];facts=[]
            for k in NAMES:
                s,w,m,v=[d[k+"_"+j] for j in ('mask','payload','conditional_mask','conditional_word')]
                frames.append(np.c_[m[:,[0,1,3]],m[:,2,None]*v])
                facts.append(WRAP(s,w))
            macro=(d["M2_mask"]==2)|(d["CPI_mask"]==2)
        sel=t>=np.datetime64("2021-07-01")
        ts=t[sel]
        target=facts[0][sel]*30+facts[2][sel]
        target=((target*30+facts[1][sel])*30+facts[3][sel])*30+facts[4][sel]
        i,j=batch(frames,sel)
        base=(i==target[:,None]).any(axis=1);alt=(j==target[:,None]).any(axis=1)
        assert tuple([base.sum(),alt.sum()])=={"H1":(926,951),"D1":(42,41)}[name]
        d=alt.astype(int)-base.astype(int)
        def aggregate(s):
            return dict(n=int(s.sum()),gain=int((d[s]>0).sum()),lost=int((d[s]<0).sum()),delta=float(d[s].mean()))
        m=ts.astype("datetime64[M]")
        h=(ts.astype("datetime64[D]")-np.datetime64("2021-06-28")).astype(int)
        ci={}
        for size in (7,14):
            z=h//size;k=np.unique(z)
            s=np.array([d[z==j].sum() for j in k]);a=np.array([(z==j).sum() for j in k])
            rng=np.random.default_rng(20261210)
            take=rng.integers(len(k),size=(10000,len(k)))
            boot=s[take].sum(1)/a[take].sum(1)
            ci[size]={"ci95":np.quantile(boot,[.025,.975]).tolist(),"blocks":len(k)}
        result[name]=dict(all=aggregate(np.ones(len(d),bool)),months={str(x):aggregate(m==x) for x in np.unique(m)},
                          announcement=aggregate(macro[sel]),ci=ci,sha256=pin)
    return result

if __name__=="__main__":print(json.dumps(audit(list(map(Path,sys.argv[1:]))),sort_keys=True,indent=2))
