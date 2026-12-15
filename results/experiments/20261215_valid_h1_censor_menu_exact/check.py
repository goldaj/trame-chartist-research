from pathlib import Path
from hashlib import sha256
import sys,json,itertools
import numpy as np
def read(p,pin):
    p=Path(p);assert sha256(p.read_bytes()).hexdigest()==pin
    with np.load(p) as f:return dict(f)
a=read(sys.argv[1],"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
b=read(sys.argv[2],"a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01")
for k in ('t','y','prior','cut'):np.testing.assert_equal(a[k],b[k])
t=a['t']; y=a['y']; o=t-3600
assert len(t)==43800 and np.all(t%3600==0) and np.all(np.diff(t)>0)
def inf(y):return int(np.datetime64(f"{y}-01-01","s").astype(int))
assert t.max()<inf(2022)
train=(o>=inf(2017))&(t<inf(2020))
base=a['cut']>a['prior']
names=sorted(['min1','min5','min15','only_shape','only_h1'])
def distinct(ref,seq,M):
    keep=[];seen=[ref]
    for q in seq:
        if not any(np.array_equal(q[M],z[M]) or np.array_equal(q[M],~z[M]) for z in seen):
            keep.append(True);seen.append(q)
        else:keep.append(False)
    return keep
A=np.array([0,1,1]).astype(bool);B=np.array([1,1,1]).astype(bool)
assert distinct(A,[A,~A,B,B,~B],np.ones(3,bool))==[False,False,True,False,False]
assert np.logical_or.reduce(np.array([[0,1,0],[1,1,0]]),axis=0).sum()==2
pred=[b[k]>a['prior'] for k in names]
flags=distinct(base,pred,train)
P=np.stack([q for q,ok in zip(pred,flags) if ok])
N=[k for k,ok in zip(names,flags) if ok]
K=list(range(len(N)))
def fit(Y):
    Y=Y[train];U=base[train];V=P[:,train]
    fix=(V==Y)&(U!=Y)
    w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    c={}
    for k in range(1,len(K)+1):
        cand=list(itertools.combinations(K,k))
        W=[w@np.logical_or.reduce(fix[list(ids)],axis=0) for ids in cand]
        c[k]=(cand[int(np.argmax(W))],float(max(W)))
    return c
chosen=fit(y)
assert chosen==fit(np.where(train,y,~y))
out=dict(train=int(train.sum()),excluded=[k for k,j in zip(names,flags) if not j],arms=N,years={})
for yr in (2020,2021):
    m=(o>=inf(yr))&(o<inf(yr+1))
    Y=y[m];U=base[m];V=P[:,m];w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    fix=(V==Y)&(U!=Y); full=w@fix.any(0); ref=w@(U==Y)
    R=[]
    for k,(ids,trgain) in chosen.items():
        union=np.logical_or.reduce(fix[list(ids)],axis=0)
        gain=w@union
        cand=list(itertools.combinations(K,k))
        vals=np.asarray([w@np.logical_or.reduce(fix[list(z)],axis=0) for z in cand])
        votes=V[list(ids)].sum(0)
        v=np.where(votes*2==k,U,votes*2>k)
        R.append(dict(k=k,menu=[N[i] for i in ids],train_gain=trgain,oracle=float(ref+gain),
            fraction_of_full=float(gain/full), flippable_repairs=int(sum(union)), majority=float(w@(v==Y)),
            same_size_min_median_max=(ref+np.quantile(vals,[0,.5,1])).tolist()))
    out['years'][yr]=dict(n=int(len(Y)),cut=float(ref),oracle_full=float(ref+full),no_repair=int(sum((U!=Y)&~fix.any(0))),
                         all_fix=int(sum(fix.any(0))),sizes=R)
print(json.dumps(out,indent=2))
