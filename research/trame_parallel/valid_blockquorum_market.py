"""Count rather than assume equally predictable minute permutations."""
from itertools import product,permutations
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_blockdead_market import words
from research.trame_parallel.valid_midnight_marker import check_midnight

def local(s,w):
    out=[0,0,0]
    for v in set(permutations(w)):
        p=s
        for z in v:
            p+=z
            if abs(p)>=2:
                out[1 if p<0 else 2]+=1
                break
        else:out[0]+=1
    return out

def table():
    a=np.zeros((3,5,5,3),dtype=int)
    for s,p,n in product((-1,0,1),range(5),range(5)):
        if p+n<=4:a[s+1,p,n]=local(s,[1]*p+[-1]*n+[0]*(4-p-n))
    return a
TABLE=table()

def scan(w):
    count=np.zeros((len(w),3),dtype=int);count[:,0]=1
    pos=np.zeros(len(w),dtype=int);x=np.zeros((len(w),3,4))
    for j in range(3):
        part=w[:,4*j:4*j+4]
        p=(part>0).sum(1);m=(part<0).sum(1)
        z=TABLE[np.clip(pos+1,0,2),p,m]
        total=z.sum(1)
        assert np.all(total>0)
        q=z*count[:,[0]];q[:,1:]+=count[:,1:]*total[:,None]
        assert np.array_equal(q.sum(1),count.sum(1)*total)
        pos+=p-m;count=q
        live=q[:,0];hit=q[:,1:].sum(1);mx=q[:,1:].max(1);both=(q[:,1:]>0).all(1)
        vals=np.c_[np.full(len(w),(j+1)/3),live/(live+hit),(q[:,2]-q[:,1])/(live+hit),mx/(live+hit)]
        for k,b in enumerate((both&(4*mx>=3*(hit+live)),both&(4*mx>=3*hit),both&(live==0))):
            i=(x[:,k,0]==0)&b;x[i,k]=vals[i]
    return x
def market(t,rows,end):
    z,ok=words(t,rows,end);q=scan(z)
    return dict(n=int(ok.sum()),n_total=len(end),unconditional=int((q[:,0,0]>0).sum()),
            conditional=int((q[:,1,0]>0).sum()),closed=int((q[:,2,0]>0).sum()),
            changed_conditional=int((q[:,0,0]!=q[:,1,0]).sum()))
def run():
    x=np.array([[-1,0,1,1,-1,0,-1,1,-1,1,-1,1]])
    assert scan(x)[0,:,0].tolist()==[0,1,0]
    check_midnight(1577836800)
    root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    ht,hx=read("M1",f,60);a,_=tr.hourly(root,54);b,_=tr.daily_record(root,38)
    assert a["t"].max()<tr.END and b["t"].max()<tr.END
    return dict(pins=pins,h1=market(ht,hx,a["t"]-3*tr.H1),d1=market(ht,hx,b["t"]-2*tr.DAY))
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
