from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.wickchoir import read

H=3600
END=1640995200

def representations(t,r):
    n=len(t)
    b=np.zeros((n,3))
    c=np.zeros((n,2))
    closes=0
    side=k=m=s=0
    lp=pp=0
    last_l=last_p=last_n=-100
    last_ph=last_sign=0
    for i,x in enumerate(r):
        if i and t[i]-t[i-1]!=H:
            side=k=m=s=0
            lp=pp=last_ph=last_sign=0
            last_l=last_p=last_n=-100
        z=int(x>0)-int(x<0)
        if side and side!=z:
            d=2*s-(k-1)*m
            ph=int(d>0)-int(d<0)
            last_l,last_ph,last_n=i,ph,k
            if pp*ph==-1 and lp*side==-1:
                last_p,last_sign=i,side
                closes+=1
                lp=pp=0
            else:
                lp,pp=side,ph
            k=m=s=0
        if z:
            s+=k*abs(x)
            m+=abs(x)
            k+=1
        side=z
        age_l=min(25,i-last_l)
        age_p=min(25,i-last_p)
        b[i]=(min(25,max(0,last_n)),last_ph,age_l)
        c[i]=(last_sign if age_p<25 else 0,age_p)
    return b,c,closes

def fit(x,y,train,monitor):
    xtr=x[train]
    yt=y[train]
    u=xtr.mean(axis=0)
    s=np.maximum(xtr.std(axis=0),1e-12)
    a=np.c_[np.ones(train.sum()),(xtr-u)/s]
    w=np.where(yt,.5/yt.mean(),.5/(1-yt.mean()))
    p=np.diag([0]+[25]*xtr.shape[1])
    q=np.linalg.solve((a.T*w)@a+p,a.T@(w*(2*yt.astype(float)-1)))
    return np.c_[np.ones(len(monitor)),(x[monitor]-u)/s]@q >= 0

def ba(y,p):
    return float((p[y].mean()+(~p[~y]).mean())/2)

def run():
    t,v=read("H1",Path("input"),H)
    t,v=t[t<END],v[t<END]
    dig=sha256(t.astype("<i8").tobytes()+v.astype("<f8").tobytes()).hexdigest()
    assert dig=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    ref=Path("exotic54/private_predictions.npz")
    assert sha256(ref.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(ref) as f:
        tr,y,prior,q=(f[k] for k in ("t","y","prior","cut"))
    assert len(tr)==43800 and tr.max()<END
    p=np.log(v[:,3]);n=len(t)
    r=np.r_[0,np.diff(p)];r[1:]=np.where(np.diff(t)==H,r[1:],0)
    ya=np.r_[v[1:,3]>v[:-1,3],False]
    ok=np.r_[np.diff(t)==H,False]
    train=ok&(t+H<1483228800-24*H)
    idx=np.searchsorted(t,tr-H)
    assert np.array_equal(t[idx],tr-H) and ok[idx].all() and np.array_equal(ya[idx],y)
    cut=q>=prior
    assert abs(ba(y,cut)-.5571427244616225)<1e-11
    # Return windows have exactly the declared length; zeros are no-change before the first close.
    a=np.c_[r,np.convolve(r,np.ones(4),"full")[:n],np.convolve(r,np.ones(24),"full")[:n],
            np.sqrt(np.convolve(r*r,np.ones(24),"full")[:n]/24)]
    b,c,num=representations(t,r)
    j=n//2
    r2=r.copy();r2[j:]=-r2[j:]
    vb,vc,_=representations(t,r2)
    assert np.array_equal(vb[:j],b[:j]) and np.array_equal(vc[:j],c[:j])
    loc=np.searchsorted(t,t-24*H)
    fresh=(t[loc]==t-24*H)
    delay=np.where(fresh[:,None],c[loc],np.array([0,25]))
    preds={"CUT":cut}
    for k,x in {"A":a,"B":np.c_[a,b],"C":np.c_[a,b,c],"D":np.c_[a,b,delay]}.items():
        preds[k]=fit(x,ya,train,idx)
    mo=tr.astype("datetime64[s]").astype("datetime64[M]")
    m=[mo==z for z in np.unique(mo)]
    counts=np.array([[(z&y).sum(),(z&~y).sum()] for z in m])
    rng=np.random.default_rng(20261212)
    boots=rng.integers(len(m),size=(2000,len(m)))
    out={}
    correct={k:prt==y for k,prt in preds.items()}
    for k,prt in preds.items():
        out[k]=dict(ba=ba(y,prt),repair=int((~correct["CUT"]&correct[k]).sum()),harm=int((correct["CUT"]&~correct[k]).sum()))
    for v in ("B","D","CUT"):
        delta=correct["C"].astype(int)-correct[v]
        weighted=np.array([[delta[z&y].sum(),delta[z&~y].sum()] for z in m])
        dist=(weighted[boots].sum(axis=1)/counts[boots].sum(axis=1)).mean(axis=1)*100
        out["C-"+v]=[100*(out["C"]["ba"]-out[v]["ba"]),*np.quantile(dist,[.025,.975])]
    print(json.dumps({"train":int(train.sum()),"n":len(tr),"months":len(m),"closes_total":num,"active_monitor":int((c[idx,1]<25).sum()),"metrics":out},indent=2))
if __name__=="__main__":
    run()
