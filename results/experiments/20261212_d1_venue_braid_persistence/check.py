import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from research.token_grammar.wickchoir import read
from research.s3r_exotic.binance_full import load_month
H=3600
END=1640995200
PERM=np.array([2,0,4,1,5,3])
D=24*H

def encode(row):
    d=np.sign(np.where(abs(row)>1,np.sign(row),0).reshape(6,12).sum(1))
    i=np.flatnonzero(d)
    m=np.r_[(d==-1).mean(),(d==0).mean(),(d==1).mean()]
    def f(x):
        k=np.flatnonzero(x)
        if not len(k):return np.array([0,0,1,0])
        b=x[k]; switches=np.flatnonzero(b[1:]!=b[:-1])+1
        return np.array([len(switches)/5,b[switches[-1]] if len(switches) else 0,(5-k[-1])/6,np.diff(np.r_[0,switches,len(b)]).max()/6])
    assert len(i)<=6
    return m,np.r_[m,f(d)],np.r_[m,f(d[PERM])]
def ph(b,z,o):
    x=o-H*np.arange(73,0,-1)
    if not all(int(i) in b and int(i) in z for i in x):return None
    d=10000*np.diff(np.log([z[int(i)]/b[int(i)] for i in x]))
    return encode(d)
def unix(y):
    return int(np.datetime64(f"{y}-01-01","s").astype(np.int64))

def main():
    a=encode(np.array([-2.]*36+[2.]*36));b=encode(np.repeat([-2.,2.]*3,12))
    assert np.array_equal(a[0],b[0]) and a[1][3]<b[1][3]
    p=Path("daily39/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(p,allow_pickle=False) as r:t,y,prior,base=[r[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and list(np.bincount(y.astype(int)))==[843,983] and max(t)<END and np.all(t%D==0)
    ht,ha=read("H1",Path("input"),H)
    k=ht<END;ht,ha=ht[k],ha[k]
    assert sha256(ht.astype("<i8").tobytes()+ha.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    bs=dict(zip(ht,ha[:,3]));bn={};src={}
    for yr in range(2018,2022):
        for m in range(1,13):
            ym=f"{yr}-{m:02}"
            _,z=load_month(Path("crossvenue02"),ym,False)
            bn.update(z)
            src[ym]=Path(f"crossvenue02/BTCUSDT-1h-{ym}.zip.CHECKSUM").read_text().split()[0]
    assert max(bn)<=END
    def equal(x,w):
        return all(np.array_equal(a,b) for a,b in zip(x,w))
    o0=unix(2019)
    assert equal(ph(bs,bn,o0),ph({**bs,o0:10000,o0+H:1},{**bn,o0:2000,o0+H:1},o0))
    arr=[]; ids=[]
    for i in np.flatnonzero((t-D>=unix(2018))&(t<END)):
        o=t[i]-D; f=ph(bs,bn,o)
        if f is not None:
            assert (bs[int(t[i])]>bs[int(o)])==y[i]
            arr.append(f);ids.append(i)
    ix=np.array(ids);o=t[ix]-D;tr=[];preds=[];years={}
    A=[np.array([f[k] for f in arr]) for k in range(3)]
    def measures(iy,pr):
        w=np.where(y[iy],.5/y[iy].sum(),.5/(~y[iy]).sum()); v=(pr>prior[iy])==y[iy]
        return [float(w@v),float(np.mean((pr-y[iy])**2))]
    for yr in (2019,2020,2021):
        m=o<unix(yr)-20*D;n=(o>=unix(yr))&(t[ix]<unix(yr+1))
        assert not np.any(m&n)
        vy=ix[n]; Q=[base[vy]]
        for x in A:
            sc=StandardScaler().fit(x[m])
            lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(x[m]),y[ix[m]])
            Q.append(expit(logit(base[vy])+np.clip(lr.decision_function(sc.transform(x[n]))-lr.intercept_[0],-1,1)*.25))
        years[yr]=[int(m.sum()),int(n.sum()),[measures(vy,z) for z in Q]]
        tr.extend(vy);preds.append(Q)
    ii=np.array(tr);Q=np.concatenate(preds,axis=1);yy=y[ii]
    hit=(Q>prior[ii])==yy
    _,blocks=np.unique((t[ii]-D).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    wt=np.stack([np.bincount(blocks,weights=~yy),np.bincount(blocks,weights=yy)],axis=1)
    g=np.array([np.stack([np.bincount(blocks,weights=h&~yy),np.bincount(blocks,weights=h&yy)],axis=1) for h in hit])
    rr=np.random.default_rng(20261212).integers(len(wt),size=(2000,len(wt)))
    ba=(g[:,rr,:].sum(2)/wt[rr].sum(1)).mean(-1)
    out={}
    for nm,pr,h in zip(("TWIN","bag","braid","permuted"),Q,hit):
        out[nm]=measures(ii,pr)+[int(sum(h&~hit[0])),int(sum(~h&hit[0]))]
    fallback=[]
    for pr in Q:
        p0=base.copy();p0[ii]=pr
        fallback.append(measures(np.arange(len(t)),p0))
    print(json.dumps(dict(n=len(ii),blocks=len(wt),annual=years,scores=out,fallback=fallback,ci=[np.quantile(ba[2]-ba[k],[.025,.975]).tolist() for k in (0,1,3)],sources=src)))
if __name__=="__main__":main()
