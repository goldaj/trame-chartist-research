"""Compare factorized own and cross-market context with joint transition benchmarks."""
import json,sys,numpy as np
from pathlib import Path
from datetime import datetime,timezone
from research.trame_parallel.world_index_gold_joint_support import inputs,load,END
def run(path):
    R=inputs(path);x,pins,_,_,_=load(Path("gold803/source"));x={t:p for t,p in x.items() if t<END}
    def s(v):return 1+int(v>.001)-int(v<-.001)
    z=[(b,(s(btc),s(sp),s(np.log(x[b]/x[a])))) for a,b,btc,sp in R if all(t in x for t in (a,b,a-3600,b-3600))]
    assert len(z)==328
    time=np.array([t for t,_ in z[1:]],int)
    X=np.array([q for _,q in z[:-1]],int);Y=np.array([q for _,q in z[1:]],int)
    idx=lambda a:a@np.array([9,3,1])
    U,V=idx(X),idx(Y)
    cutoff=int(datetime(2021,3,1,tzinfo=timezone.utc).timestamp())
    T=time<cutoff;J=~T
    assert T.sum()>=75 and time.max()<END
    m=np.stack([np.bincount(Y[T,i],minlength=3)+1 for i in range(3)]);m=m/m.sum(1,keepdims=True)
    pm=(m[0,:,None,None]*m[1,None,:,None]*m[2,None,None,:]).ravel()
    f=np.bincount(V[T],minlength=27)+1;f=f/f.sum()
    hist=np.zeros((27,27))
    np.add.at(hist,(U[T],V[T]),1)
    trans=(hist+10*f)/(hist.sum(1,keepdims=True)+10)
    Z=U[J];eye=np.eye(27)[Z];v=V[J]
    arms=dict(product=np.repeat(pm[None,:],len(v),0),frequency=np.repeat(f[None,:],len(v),0),
              persistence=.5*eye+.5*f,markov=trans[Z])
    YT=Y[T];XT=X[T];XZ=X[J]
    def product(fs):
        a,b,c=fs
        return (a[:,:,None,None]*b[:,None,:,None]*c[:,None,None,:]).reshape(-1,27)
    for k,rel in (("factor_own",0),("factor_other",1),("factor_all_sparse",2)):
        factors=[]
        for i in range(3):
            cols=[i] if rel==0 else ([(i+1)%3] if rel==1 else [0,1,2])
            dim=3**len(cols);weights=3**np.arange(len(cols)-1,-1,-1)
            ktrain=XT[:,cols]@weights;kmon=XZ[:,cols]@weights
            counts=np.zeros((dim,3))
            np.add.at(counts,(ktrain,YT[:,i]),1)
            q=(counts+10*m[i])/(counts.sum(1,keepdims=True)+10)
            factors.append(q[kmon])
        arms[k]=product(factors)
    agg={}
    for k,p in arms.items():
        w=p.reshape(-1,3,3,3)
        score=dict(joint_bits=float(-np.log2(p[np.arange(len(v)),v]).mean()),joint_exact=float((p.argmax(1)==v).mean()),fields={})
        for i,k0 in enumerate(("BTC","SP500","PAXG")):
            q=w.sum(axis=tuple(j for j in (1,2,3) if j!=i+1))
            a=Y[J,i]
            score["fields"][k0]=dict(bits=float(-np.log2(q[np.arange(len(a)),a]).mean()),exact=float((q.argmax(1)==a).mean()))
        agg[k]=score
    return dict(train_n=int(T.sum()),monitor_n=int(J.sum()),symbols=27,joint_nonempty_train=int((hist.sum(0)>0).sum()),
        rare_condition_states=int((hist.sum(1)<3).sum()),paxg_pins=pins,scores=agg,
        task="next eligible market word, conditional on that interval existing, no calendar or BTC native-horizon score")
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
