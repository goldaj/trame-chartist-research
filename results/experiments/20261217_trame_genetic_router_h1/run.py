"""Frozen equal-budget genetic vs random comparison on BTC H+1."""
from collections import Counter
import hashlib, itertools, json, random, sys
from pathlib import Path
import numpy as np
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
z=np.load(p)
t=z['t']; y=z['y'].astype(bool); base=z['cut']>z['prior']
def at(i):return np.datetime64(f'{i}-01-01','s').astype('int64')
assert t.min()>=at(2017) and t.max()<at(2022) and (np.diff(t)>0).all()
years=[(t>=at(i))&(t<at(i+1)) for i in range(2017,2022)]
tr=t<at(2020); te=~tr
spread=np.abs(z['cut']-z['prior'])
hour=(((t-3600)//3600)%24)//6
cont=np.r_[False,np.diff(t)==3600]
seen={base[tr].tobytes()}; names=[]; predicates=[]
for k in sorted(set(z.files)-{'t','y','prior','cut','constant'}):
    vote=z[k]>z['prior']; code=vote[tr].tobytes()
    if code in seen:continue
    seen.add(code); names.append(k)
    d=vote!=base; narrow=np.abs(z[k]-z['prior'])<spread; wide=np.abs(z[k]-z['prior'])>spread
    prev=np.roll(d,1)
    predicates.append([d,[None,base,~base],[None,narrow,wide],[None,cont&prev,cont&~prev],[None,*[hour==i for i in range(4)]]])
def complexity(g):return sum(x>0 for x in g[1:])
def mask(g):
    if g is None:return np.zeros(len(t),dtype=bool)
    D=predicates[g[0]]; m=D[0].copy()
    for i,k in enumerate(g[1:],1):
        if k:m&=D[i][k]
    return m
space=[g for g in itertools.product(range(len(names)),range(3),range(3),range(3),range(5)) if complexity(g)<=3]
assert len(space)>=96
cache={}
def measure(g):
    if g in cache:return cache[g]
    m=mask(g); win=m&(base!=y); loss=m&(base==y)
    flips=[int((m&a).sum()) for a in years[:3]]
    delta=[50*sum(((win&a&(y==b)).sum()-(loss&a&(y==b)).sum())/(a&(y==b)).sum() for b in (False,True)) for a in years[:3]]
    score=min(delta)-.02*complexity(g) if min(flips)>=24 else -999.
    cache[g]=(round(score,12),flips,delta)
    return cache[g]
def ranking(g):return (-(measure(g)[0] if g is not None else 0),complexity(g) if g else 0, g or ())
def choose(pop):return min([None,*pop],key=ranking)
def random_search(seed):
    rng=random.Random(seed)
    a=rng.sample(space,12)
    return a+rng.sample([b for b in space if b not in set(a)],84)
def genetic(seed):
    rng=random.Random(seed)
    pop=rng.sample(space,12); used=set(pop); fallback=0
    def parent():return min(rng.sample(pop,2),key=ranking)
    while len(used)<96:
        for _ in range(768):
            a=parent()
            if rng.randrange(2):
                b=parent(); u=[rng.choice([x,y]) for x,y in zip(a,b)]
            else:
                u=list(a); j=rng.randrange(5); rngsize=[len(names),3,3,3,5][j]
                u[j]=rng.choice([x for x in range(rngsize) if x!=u[j]])
            if complexity(u)>3:u[rng.choice([i for i in range(1,5) if u[i]])]=0
            c=tuple(u)
            if c not in used:break
        else:
            c=rng.choice([q for q in space if q not in used]); fallback+=1
        used.add(c); pop=sorted([*pop,c],key=ranking)[:12]
    return sorted(used),fallback
def rep(g):
    m=mask(g); a=base^m
    def bal(v,idx):return 50*(v[idx&y].mean()+(~v[idx&~y]).mean())
    return dict(genome=g,expert=names[g[0]] if g else None,
                penalized_train=cache[g][0] if g else 0.,
                train_flips=cache[g][1] if g else [0]*3,train_delta=cache[g][2] if g else [0.]*3,
                monitor=[dict(n=int(i.sum()),score=float(bal(a,i)),baseline=float(bal(base,i)),
                repairs=int((i&m&(base!=y)).sum()),harms=int((i&m&(base==y)).sum())) for i in [te,*years[3:]]])
out=dict(experts=names,space=len(space),random=[],genetic=[])
for s in range(16):
    a=random_search(s); b,f=genetic(s); assert set(a[:12])<=set(b)
    assert len(set(a))==len(set(b))==96
    wa=choose(a); wb=choose(b)
    out['random'].append(rep(wa))
    out['genetic'].append(rep(wb)|dict(fallback=f))
out['single']=rep(choose([q for q in space if complexity(q)<=1]))
out['exact_train_menu']=rep(choose(space))
eligible=[g for g in space if min(measure(g)[1])>=24]
out['support_qualified']=len(eligible)
out['best_eligible_score']=max(measure(g)[0] for g in eligible) if eligible else None
print(json.dumps(out,indent=2))
