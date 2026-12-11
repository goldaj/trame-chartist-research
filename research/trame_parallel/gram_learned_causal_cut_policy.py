"""Small, chronologically selected family of grammar-switching policies."""
from collections import Counter
import json,numpy as np
from random import Random

def tokenize(x,policy):
    z=previous=0; origin=0;amplitude=0;occupied={0};last=before=None;out=[]
    for i,xi in enumerate(x,1):
        age=i-origin
        if age==1:
            if last is None or before is None:state=0
            else:
                gain=abs(last[0])*before[1]>abs(before[0])*last[1]
                state=2*int(last[0]>0)+int(gain)
            revisits=bool(policy & (1<<state))
        z+=int(xi);amplitude+=abs(int(xi))
        hit=(z in occupied) if revisits else abs(z)>=3
        occupied.add(z)
        if age>=2 and (hit or age==6):
            out.append((origin,i,int(revisits),z,amplitude,state))
            before,last=last,(z,amplitude)
            z=0;amplitude=0;origin=i;occupied={0}
    return tuple(out)
def direction(x,policy):
    pred=np.zeros(len(x),bool);z=tokenize(x,policy)
    for (a,b,mode,end,total,state),future in zip(z,z[1:]+((len(x),len(x)+1,0,0,0,0),)):
        pred[b-1:future[1]-1]=end>0
    return pred
def ba(y,p):
    return float((p[y].mean()+(~p[~y]).mean())/2)
def select(matrix,y,regions):
    return min(range(len(matrix)),key=lambda p:(-sum(ba(y[s],matrix[p,s]) for s in regions),p))
def run():
    rng=np.random.default_rng(864);x=rng.choice([-2,-1,1,2],32000)
    p=np.asarray([direction(x,i) for i in range(16)])
    split=(slice(128,6000),slice(6000,12000),slice(12000,18000))
    end=slice(18128,len(x))
    true=11
    y=p[true]^(rng.random(len(x))<.18);noise=rng.random(len(x))<.5
    i,j=select(p,y,split),select(p,noise,split)
    assert i==true
    for m in range(16):
        full=tokenize(x,m)
        for k in (127,3000,11999,15065,20001):
            assert tuple(z for z in full if z[1]<=k)==tokenize(x[:k],m)
    print(json.dumps(dict(planted=true,selected=i,holdout=ba(y[end],p[i,end]),
        holdout_every_escape=ba(y[end],p[0,end]),holdout_every_revisit=ba(y[end],p[15,end]),
        holdout_original_efficiency=ba(y[end],p[10,end]),noise_selected=j,noise_holdout=ba(noise[end],p[j,end]),policy_tied_output_pairs=sum(np.array_equal(a,b) for k,a in enumerate(p) for b in p[k+1:]),states=Counter(z[-1] for z in tokenize(x,true))),sort_keys=True,indent=2))
if __name__=="__main__":run()
