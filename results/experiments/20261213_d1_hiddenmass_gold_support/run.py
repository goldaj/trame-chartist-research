import json
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar.hiddenmass_gold_h1_1010 import make
from research.trame_parallel.world_gold_barrier_bounds import load,btc_tape

H=3600;D=24*H;limit=1640995200
p=Path('daily39/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
with np.load(p) as z:t=z['t']
assert (np.diff(t)==D).all() and (t%D==0).all() and t.max()<limit
b,bpin,_=btc_tape(Path('crossvenue02'))
g,gpin,*_=load(Path('gold803/source'))
f=lambda p: np.log(p[3]/p[0])
rows=[];ends=[]
for tt in t:
    end=int(tt)-D-H
    ttape=list(range(end-20*H,end+1,H))
    if not all(j in b and j in g and j-D in g for j in ttape): continue
    ends.append(tt)
    rows.append([[f(b[j]),f(g[j]),f(g[j-D])] for j in ttape])
xy=np.array(rows).reshape(-1,7,3)
_,n=make(xy[:,:,0],xy[:,:,1],xy[:,:,2])
n=np.stack(n,axis=1).reshape(len(ends),3,3)
bounds=int(np.datetime64('2021','s').astype(int))
active=(n>0).any(1)
out={}
for name,m in dict(TRAIN=np.array(ends)<bounds-D, MONITOR=np.array(ends)>=bounds).items():
    out[name]=dict(N=int(m.sum()),active=active[m].sum(0).tolist(),
        common=int(active[m].all(1).sum()),
        different_both=int(((n[m,:,0]>0)&(n[m,:,1]>0)&(n[m,:,0]!=n[m,:,1])).any(1).sum()),
        any_difference=int((n[m,:,0]!=n[m,:,1]).any(1).sum()))
print(json.dumps(out))

