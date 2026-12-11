"""Clock-conditioned marginal prediction, on fixed monitor origins."""
import json,sys,numpy as np
from pathlib import Path
from datetime import datetime,timezone
from research.trame_parallel.world_index_gold_joint_support import inputs,load,END
def run(path):
    R=inputs(path);x,pins,_,_,_=load(Path("gold803/source"));x={t:p for t,p in x.items() if t<END}
    def s(v):return 1+int(v>.001)-int(v<-.001)
    z=[(b,(s(btc),s(sp),s(np.log(x[b]/x[a]))),23*3600<=b-a<=25*3600) for a,b,btc,sp in R if all(t in x for t in (a,b,a-3600,b-3600))]
    assert len(z)==328
    time=np.array([t for t,_,_ in z[1:]],int)
    X=np.array([q for _,q,_ in z[:-1]],int);Y=np.array([q for _,q,_ in z[1:]],int)
    G=np.array([g for _,_,g in z[:-1]]);N=np.array([g for _,_,g in z[1:]])
    U,V=X@np.array([9,3,1]),Y@np.array([9,3,1])
    lag=np.array([False]+[g for _,_,g in z[:-2]])
    eligible=time<int(datetime(2021,3,1,tzinfo=timezone.utc).timestamp())
    J=~eligible
    T=eligible.copy(); T[0]=False
    assert (T.sum(),J.sum())==(119,207) and time.max()<END
    m=np.stack([np.bincount(Y[T,i],minlength=3)+1 for i in range(3)]);m=m/m.sum(1,keepdims=True)
    pm=(m[0,:,None,None]*m[1,None,:,None]*m[2,None,None,:]).ravel()
    f=np.bincount(V[T],minlength=27)+1;f=f/f.sum();hist=np.zeros((27,27))
    np.add.at(hist,(U[T],V[T]),1)
    trans=(hist+10*f)/(hist.sum(1,keepdims=True)+10)
    Z=U[J];v=V[J]
    arms=dict(product=np.repeat(pm[None,:],len(v),0),markov=trans[Z])
    for name,c in (("current_clock",G),("lagged_clock",lag)):
        fs=[]
        for i in range(3):
            hist=np.stack([np.bincount(Y[T&(c==g),i],minlength=3) for g in (False,True)])
            vec=(hist+24*m[i])/(hist.sum(1,keepdims=True)+24)
            fs.append(vec[c[J].astype(int)])
        a,b,d=fs
        arms[name]=(a[:,:,None,None]*b[:,None,:,None]*d[:,None,None,:]).reshape(-1,27)
    g,n=G[J],N[J];whole=np.ones(len(v),bool)
    masks={"all":whole,"known_23to25h":g,"known_other":~g}
    parts={}
    for i in (0,1):
        for j in (0,1):parts[f"known_{i}_next_{j}"]=(g==i)&(n==j)
    def score(p,m):return None if not m.any() else dict(bits=float(-np.log2(p[np.arange(len(v)),v][m]).mean()),exact=float((p.argmax(1)[m]==v[m]).mean()))
    out={k:dict(n=int(m.sum()),scores={a:score(p,m) for a,p in arms.items()}) for k,m in (masks|parts).items()}
    assert sum(o["n"] for k,o in out.items() if "_next_" in k)==207
    for a in arms:
        implied=sum(o["n"]*o["scores"][a]["bits"] for k,o in out.items() if "_next_" in k and o["n"])/207
        assert abs(implied-out["all"]["scores"][a]["bits"])<1e-10
    return dict(train=119,monitor=207,strata=out,paxg_pins=pins)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
