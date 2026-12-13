import json
from statistics import NormalDist
from math import sqrt,ceil
import numpy as np

def var(p,pi,V):
    return V*p*(1-p)/4*(1/pi+1/(1-pi))

alpha=NormalDist().inv_cdf(.95)
beta=NormalDist().inv_cdf(.8)
grid={}
for p in (.61,.62,.64):
    for pi in (.4,.5):
        for V in (1,2,4):
            n=ceil((alpha*sqrt(var(.6,pi,V))+beta*sqrt(var(p,pi,V)))**2/(p-.6)**2)
            grid[p,pi,V]=n
assert all(grid[p,pi,1]<grid[p,pi,2]<grid[p,pi,4]
           for p in (.61,.62,.64) for pi in (.4,.5))
assert all(grid[.61,.5,V]>grid[.62,.5,V]>grid[.64,.5,V] for V in (1,2,4))
assert all(grid[p,.4,V]>grid[p,.5,V] for p in (.61,.62,.64) for V in (1,2,4))
rng=np.random.default_rng(20261213); R=20000; sims={}
for p in (.61,.62,.64):
    n=grid[p,.5,1]; a=n//2; b=n-a
    obs=[]
    for q in (p,.6):
        x=rng.binomial(a,q,R)/a; y=rng.binomial(b,q,R)/b
        lo=(x+y)/2-alpha/2*np.sqrt(x*(1-x)/a+y*(1-y)/b)
        obs.append(float(np.mean(lo>=.6)))
    assert abs(obs[0]-.8)<=.03 and abs(obs[1]-.05)<=.02
    sims[p]=obs
print(json.dumps({"N":{str(k):v for k,v in grid.items()},"power_and_size":sims}))

