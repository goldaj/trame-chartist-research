"""Decode the joint block outcome from already frozen factorized forecasts."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import sys,json
from research.trame_parallel.world_failure_budget import PINS,NAMES

def best(frames,k):
    n=len(frames[0]);w=np.ones((n,1));key=np.zeros((n,1),np.int64)
    for p in frames:
        radix=p.shape[1]
        z=(w[:,:,None]*p[:,None,:]).reshape(n,-1)
        ix=(key[:,:,None]*radix+np.arange(radix)).reshape(n,-1)
        j=np.lexsort((ix,-z),axis=1)[:,:k]
        w=np.take_along_axis(z,j,1);key=np.take_along_axis(ix,j,1)
    return w,key

def eval_(facts,forecasts,h=20):
    n=len(facts[0][0]);subset={};codes=np.zeros(n,np.int64);old=np.zeros_like(codes)
    frames=[];proba=np.ones(n);block=[]
    for (s,y),(m,v) in zip(facts,forecasts,strict=True):
        p=np.c_[m[:,[0,1,3]],m[:,2,None]*v]
        np.testing.assert_allclose(p.sum(1),1.,atol=1e-12)
        wrap=lambda s,y:np.where(s==2,3+y,np.where(s==3,2,s))
        true=wrap(s,y);ref=wrap(m.argmax(1),v.argmax(1))
        codes=codes*30+true;old=old*30+ref
        proba*=p[np.arange(n),true]
        block.append((true,ref,p.argmax(1)))
        frames.append(p)
    paths=[]
    for start in range(0,n,256):
        _,out=best([p[start:start+256] for p in frames],h)
        paths.append(out)
    top=np.concatenate(paths)
    return old,codes,top,proba,block

def run(paths):
    a=np.array([[.4,.4,.2]]);b=np.array([[.2,.3,.5]]);c=np.array([[.25,.25,.5]])
    v,z=best([a,b,c],12)
    full=np.einsum("i,j,k->ijk",a[0],b[0],c[0]).ravel()
    e=np.lexsort((np.arange(len(full)),-full))[:12]
    np.testing.assert_array_equal(z[0],e)
    np.testing.assert_array_equal(v[0],full[e])
    ans={}
    for (h,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d["t"].astype("datetime64[s]")
            assert len(t)==n and t.max()<np.datetime64("2022-01-01")
            f=[(d[m+"_mask"],d[m+"_payload"]) for m in NAMES]
            pred=[(d[m+"_conditional_mask"],d[m+"_conditional_word"]) for m in NAMES]
            old,y,w,q,bl=eval_(f,pred)
        macro=(f[3][0]==2)|(f[4][0]==2)
        assert np.count_nonzero(old==y)==count and macro.sum()==17
        def stat(s):
            return {"n":int(s.sum()),"original":int((old[s]==y[s]).sum()),
                    **{f"top{k}":int((w[s,:k]==y[s,None]).any(1).sum()) for k in (1,5,20)},
                    "top1_changes":int((w[s,0]!=old[s]).sum()),"bits_unchanged":float(-np.log2(q[s]).mean())}
        ans[h]={"sha256":pin,"all":stat(np.ones(n,bool)),"macro":stat(macro),
                "per_block":{m:{"old":int((y==o).sum()),"new":int((y==r).sum()),"changes":int((o!=r).sum())}
                             for m,(y,o,r) in zip(NAMES,bl)}}
    print(json.dumps(ans,indent=2,sort_keys=True))
if __name__=="__main__":run(list(map(Path,sys.argv[1:])))
