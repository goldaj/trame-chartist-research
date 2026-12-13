from pathlib import Path
from hashlib import sha256
import sys
import json
import numpy as np

def area(m,r):
    return .5*np.sum(m*np.roll(r,-1,axis=1)-r*np.roll(m,-1,axis=1),axis=1)

def analyze(t,y,p,q):
    day=86400
    assert len(t)==1826 and np.all(np.diff(t)==day) and np.all(t%day==0)
    assert t.max()<1640995200
    z=np.array([[0,1,1,0]],float); w=np.array([[0,0,1,1]],float)
    assert area(z,w)[0]==1 and area(z[:,::-1],w[:,::-1])[0]==-1
    want=t[:,None]-day*np.arange(9,1,-1)
    i=np.searchsorted(t,want)
    ok=(t[i]==want).all(1)
    assert np.all(t[i[ok]]<=t[ok,None]-2*day)
    x=q-p;r=y-q
    j=np.flatnonzero(ok)[100]
    assert np.all(np.where(t>=t[j]-day,999,r)[i[j]]==r[i[j]])
    m,rp=x[i],r[i]; A=area(m,rp); perm=[0,2,4,6,1,3,5,7]
    flat=np.c_[m.mean(1),rp.mean(1),np.abs(A)]
    F={"unsigned":flat,"signed":np.c_[flat,A],"permuted":np.c_[flat,area(m[:,perm],rp[:,perm])]}
    cross=int(np.datetime64("2019-01-01","s").astype("int64"))
    train=(t<cross-20*day)&ok; mon=t>=cross; use=ok[mon]
    Y=y[mon].astype(bool); P=p[mon]; Q=q[mon]; base=Q>P
    g=np.unique((t[mon]-day).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)[1]
    bs=np.random.default_rng(20261213).integers(g.max()+1,size=(2000,g.max()+1))
    den=np.array([np.bincount(g,weights=Y==v)[bs].sum(1) for v in (0,1)])
    assert (den>0).all()
    def score(w):
        d=w>P;j=(d==Y).astype(int)-(base==Y).astype(int)
        sums=np.array([np.bincount(g,weights=j*(Y==v))[bs].sum(1) for v in (0,1)])
        return dict(ba=float(100*(d[Y].mean()+(~d[~Y]).mean())/2),
            brier=float(np.mean((w-Y)**2)),rep=int((j>0).sum()),harm=int((j<0).sum()),
            ci=np.quantile(100*(sums/den).mean(0),[.025,.975]).tolist())
    out=dict(train=int(train.sum()),MON=int(mon.sum()),common=int(use.sum()),twin=score(Q))
    for label,v in F.items():
        avg=v[train].mean(0);sd=np.maximum(v[train].std(0),1e-8)
        u=(v[train]-avg)/sd
        beta=np.linalg.solve((u.T@u)/len(u)+.1*np.eye(u.shape[1]),(u.T@r[train])/len(u))
        f=(v[mon][use]-avg)/sd
        def prob(a):
            p=Q.copy();p[use]=np.clip(Q[use]+.5*a@beta,0,1);return p
        w=prob(f);out[label]=score(w)
        if label=="signed":
            a=f.copy();a[:,-1]=0; masked=prob(a);out["masked"]=score(masked)
            out["changed_from_masked"]=int(((w>P)!=(masked>P)).sum())
            out["attribution"]={}
            for name,other in (("TWIN",Q),("masked",masked)):
                switch=(w>P)!=(other>P)
                v=(w-Y)**2-(other-Y)**2
                repairs=(w>P)==Y
                old=(other>P)==Y
                out["attribution"][name]={
                    "switch":int(switch.sum()),"repair":int((repairs&~old).sum()),
                    "harm":int((~repairs&old).sum()),
                    "brier_switch":float(v[switch].sum()/len(Y)),
                    "brier_same":float(v[~switch].sum()/len(Y))}
            win=((w>P)==Y)|(base==Y)
            out["oracle_solo_pp"]=float(50*(win[Y].mean()+win[~Y].mean()))
    return out

if __name__=="__main__":
    f=Path(sys.argv[1])
    assert sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as a:
        print(json.dumps(analyze(*(a[k] for k in ("t","y","prior","additive"))),indent=2))
