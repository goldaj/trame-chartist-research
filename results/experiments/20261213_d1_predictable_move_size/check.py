
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.s3r_exotic.orbit import ridge
from research.token_grammar.wickchoir import read
H=3600
def features(t,p,lo,hi,i):
    a=abs(np.diff(np.log(p[:,-1])))
    def window(k):
        x=a[i[:,None]-np.arange(k,0,-1)]
        return np.c_[np.median(x,axis=1),x.max(axis=1)]
    ang=((t[i]//DAY+3)%7)*2*np.pi/7
    return [np.c_[window(7),window(20),np.log(hi[i].max(axis=1)/lo[i].min(axis=1))],
            a[i-1,None],np.c_[np.sin(ang),np.cos(ang)]]
def main():
    end,x=read("H1",Path("input"),H)
    k=np.searchsorted(end,END);end,x=end[:k],x[:k]
    assert sha256(end.astype("<i8").tobytes()+x.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    ds=[daily(end-H,x[:,j]) for j in (3,2,1,4)]
    t,p=ds[0];L,U,v=[y[1] for y in ds[1:]]
    for s,_ in ds[1:]:np.testing.assert_array_equal(t,s)
    assert np.all(L<=p) and np.all(p<=U)
    i=cohort(t);target=t[i+1]; y=p[i+1,-1]>p[i,-1]
    big=np.abs(np.log(p[i+1,-1]/p[i,-1]))>=.01
    F=features(t,p,L,U,i)
    stop=i[400]+1
    for a,b in zip(F,features(t[:stop],p[:stop],L[:stop],U[:stop],i[:401])):
        np.testing.assert_array_equal(a[:401],b)
    base=encode(t,p,i,v)["additive"]
    ix=[]; P=[[],[],[]]; S=[[],[],[]]; B=[]; prior=[]
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),"s").astype(int));e=int(np.datetime64(str(yr+1),"s").astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<e)
        ix.extend(np.flatnonzero(te));prior.extend([y[tr].mean()]*te.sum())
        B.extend(ridge(base[tr],base[te],y[tr]))
        for f,p,sel in zip(F,P,S):
            g=StandardScaler().fit(f[tr])
            lr=LogisticRegression(C=.1,max_iter=400,tol=1e-10).fit(g.transform(f[tr]),big[tr])
            ch=np.quantile(lr.predict_proba(g.transform(f[tr]))[:,1],.8)
            q=lr.predict_proba(g.transform(f[te]))[:,1]
            p.extend(q);sel.extend(q>=ch)
    y,t,big=y[ix],target[ix],big[ix]
    assert len(y)==1826 and t.max()<END
    p=Path("daily39/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(p,allow_pickle=False) as g:
        for name,val in [("t",t),("y",y),("prior",prior)]:np.testing.assert_array_equal(g[name],val)
        np.testing.assert_allclose(g["additive"],B,rtol=0,atol=1e-12)
        np.testing.assert_array_equal(g["additive"]>g["prior"],np.asarray(B)>prior)
    hit=(np.array(B)>prior)==y
    w=np.where(y,.5/sum(y),.5/sum(~y)); bal=w*(hit-.5)
    def block(g):
        return dict(n=int(sum(g)),move_rate=float(np.mean(big[g])),recall=float(sum(big&g)/sum(big)),
                    weight=float(sum(w[g])), edge=float(sum(bal[g])))
    R=[]
    for q,g in zip(np.array(P),np.array(S)):
        R.append(dict(auc=roc_auc_score(big,q),brier=float(np.mean((q-big)**2)),**block(g)))
    print(json.dumps(dict(n=len(y),n_big=int(sum(big)),ba=float(w@hit),spread=[block(big),block(~big)],tests=R)))
if __name__=="__main__":main()
