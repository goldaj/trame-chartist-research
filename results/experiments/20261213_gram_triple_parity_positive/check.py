from itertools import product,combinations
import numpy as np
def data(start):
    z=[]
    for seed in range(start,start+4):
        for bits in product((-1,1),repeat=3):
            word=[]
            for j,b in enumerate(bits):
                low,high=42*seed+4*j,42*seed+4*j+1+seed%3
                word.extend((low,high) if b==1 else (high,low))
            z.append((tuple(word),np.prod(bits)))
    return z
def order(x):
    return tuple(int(np.sign(x[i+1]-x[i])) for i in (0,2,4))
def matrix(z,kind):
    rows=[]
    for raw,y in z:
        if kind=="sorted":
            raw=sum((tuple(sorted(raw[i:i+2])) for i in (0,2,4)),())
        x=order(raw)
        if kind in ("triple","sorted"):
            rows.append([np.prod(x)])
        else:
            rows.append([*x,*[a*b for a,b in combinations(x,2)]])
    return np.asarray(rows)
A=data(1);B=data(11)
assert not ({v for pair,y in A for v in pair}&{v for pair,y in B for v in pair})
for a,y in A+B:
    assert order(a+(999,0))==order(a)
u=np.array([y for _,y in A]);v=np.array([y for _,y in B])
a=np.array([order(x) for x,_ in A]);b=np.array([order(x) for x,_ in B])
for n in (1,2):
    for js in combinations(range(3),n):
        for vals in product((-1,1),repeat=n):
            scope=np.all(a[:,js]==vals,axis=1)
            assert scope.any() and u[scope].mean()==0
def score(p):return float(np.mean((p>0)==(v>0)))
for kind in ("pairs","triple","sorted"):
    X,Z=matrix(A,kind),matrix(B,kind)
    w=np.linalg.solve(X.T@X+np.eye(X.shape[1]),X.T@u)
    print(kind,score(Z@w))
# Greedy zero-Gini split refuses every root because both children retain 50/50.
assert all(u[a[:,i]==1].mean()==u[a[:,i]==-1].mean()==0 for i in range(3))
leaf={tuple(x):float(u[np.all(a==x,axis=1)].mean()) for x in a}
print("greedy_stop",score(np.zeros(len(B))),"forced_tree",score(np.array([leaf[tuple(x)] for x in b])))
