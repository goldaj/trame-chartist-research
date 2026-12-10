"""Explain factorized joint ranking misses with macro values fixed only retrospectively."""
import json,sys
from hashlib import sha256
from pathlib import Path
from collections import Counter
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES
from research.trame_parallel.world_joint_decision import best
from research.trame_parallel.world_announcement_oracle import WRAP

def ranks(f,y):
    idx=[np.arange(len(v)) for v in f];single=np.array([np.count_nonzero((v>v[t])|((v==v[t])&(j<t)))+1 for v,t,j in zip(f,y,idx)])
    if any(v[t]==0 for v,t in zip(f,y)):return single,None
    mass=((f[0][:,None,None]*f[1][None,:,None])*f[2][None,None,:]).ravel()
    q=(y[0]*len(f[1])+y[1])*len(f[2])+y[2]
    true=mass[q]
    rank=int(np.count_nonzero(mass>true)+np.count_nonzero(mass[:q]==true)+1)
    assert rank>=single.prod()
    return single,rank

def run(paths):
    for f,y,m in (
      ([[4,7,6,1,8],[3,2,5,4,7],[6,1,8,3,2]],[3,3,3],([5,3,3],113)),
      ([[2,5,4,7,6],[1,8,3,2,5],[4,7,6,1,8]],[4,2,1],([2,3,2],34))):
        a,b=ranks([np.asarray(v) for v in f],y);assert (a.tolist(),b)==m
    out={}
    for (name,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d['t'].astype('datetime64[s]')
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64('2022-01-01')
            e=(d['M2_mask']==2)|(d['CPI_mask']==2);assert e.sum()==17
            truth=[];frames=[]
            for k in NAMES[:3]:
                s,w,m,v=[d[k+"_"+j][e] for j in ('mask','payload','conditional_mask','conditional_word')]
                truth.append(WRAP(s,w));frames.append(np.c_[m[:,[0,1,3]],m[:,2,None]*v])
        _,beam=best(frames,20);y=np.stack(truth,1)
        packed=(y[:,0]*30+y[:,1])*30+y[:,2]
        counter=Counter();outside=np.zeros(3,int);joint=[]
        for i,j in enumerate(y):
            f=[v[i] for v in frames]
            a,b=ranks(f,j);outside+=a>20
            if b is not None:
                assert bool((beam[i]==packed[i]).any())==(b<=20)
                if b<=20: assert beam[i,b-1]==packed[i]
                joint.append(b)
            if b is None:label="zero_mass"
            elif b<=20:label="joint_top20"
            elif (a>20).any():label="one_reader_outside"
            elif a.prod()>20:label="rank_product_outside"
            else:label="combination_competition"
            counter[label]+=1
        assert sum(counter.values())==17 and counter["joint_top20"]==(3 if name=="H1" else 2)
        out[name]=dict(n=17,categories={k:counter[k] for k in ("zero_mass","joint_top20","one_reader_outside","rank_product_outside","combination_competition")},
                outside_by_reader=dict(zip(NAMES[:3],outside.tolist())),joint_median=float(np.median(joint)),sha256=pin)
    return out
if __name__=="__main__":print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2,sort_keys=True))
