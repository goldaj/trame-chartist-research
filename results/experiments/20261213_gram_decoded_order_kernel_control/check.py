from itertools import product
import json
import numpy as np

def z(a,b):
    s=np.maximum(1,a.std(0));m=a.mean(0)
    return (a-m)/s,(b-m)/s

def enc(r):
    return np.eye(4)[r].reshape((len(r),12))

def labels(r):
    return np.c_[r[:,-1]==2,(r==1).any(1),(r[:,0]==r[:,2])&(r[:,0]!=r[:,1])]

def predict(K,C,L):
    return np.clip(L.mean(0)+C@np.linalg.solve(K+(.1*len(L))*np.eye(len(L)),L-L.mean(0)),0,1)

def main():
    train=np.array(list(product(range(4),repeat=3)))
    test=np.array([(0,2,1),(3,1,2),(2,0,2),(1,3,1),(2,2,0),(1,1,1),(0,3,2),(3,1,0)])
    X,S=z(enc(train),enc(test))
    names=("base","rotation_globale","rotation_de_test_distincte","histogramme","copies_brutes","copies_compensees")
    T,Q=z(enc(np.roll(train,1,axis=1)),enc(np.roll(test,1,axis=1)))
    _,V=z(enc(np.roll(train,1,axis=1)),enc(np.roll(test,2,axis=1)))
    A,B=z(np.eye(4)[train].sum(1),np.eye(4)[test].sum(1))
    dup=np.r_[np.arange(12),np.arange(4),np.arange(4)]
    w=np.sqrt(np.bincount(dup)[dup])
    parts=[(X,S),(T,Q),(T,V),(A,B),(X[:,dup],S[:,dup]),(X[:,dup]/w,S[:,dup]/w)]
    K=X@X.T;C=S@X.T;L=labels(train)
    R=predict(K,C,L);p=L.mean(0)
    W=np.linalg.solve(X.T@X+len(X)*.1*np.eye(X.shape[1]),X.T@(L-p))
    np.testing.assert_allclose(R,np.clip(p+S@W,0,1),rtol=0,atol=1e-12)
    out={}
    for name,(x,s) in zip(names,parts):
        a,b=x@x.T,s@x.T
        f=predict(a,b,L)
        out[name]=dict(train_gram=float(np.max(abs(a-K))),cross_gram=float(np.max(abs(b-C))),
            max_probability_delta=float(np.max(abs(f-R))),decision_changes=list(map(int,((f>p)!=(R>p)).sum(0))),
            robust_changes=list(map(int,((((f>p)!=(R>p))&(np.abs(f-p)>1e-12)&(np.abs(R-p)>1e-12))).sum(0))))
    for same in ("rotation_globale","copies_compensees"):
        r=out[same];assert max(r["train_gram"],r["cross_gram"],r["max_probability_delta"])<1e-12
        assert sum(r["robust_changes"])==0
    q=out["rotation_de_test_distincte"];assert q["train_gram"]<1e-12 and q["cross_gram"]>0 and q["max_probability_delta"]>0
    print(json.dumps(out,indent=2))
if __name__=="__main__":main()
