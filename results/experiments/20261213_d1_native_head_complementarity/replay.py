import json,sys,hashlib
from pathlib import Path
import numpy as np
from itertools import combinations
HEADS=('daily','compass','hours1','hours3','hours6','only_price','only_volume')
GROUPS={'bases':(0,1),'resolutions':(2,3,4),'features':(5,6)}
def main(path):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(path,allow_pickle=False) as g:
        t,Y=g['t'],g['y'].astype(int);p=g['prior'];B=(g['additive']>p)==Y; V=np.stack([g[k]>p for k in HEADS])
    assert len(t)==1826 and np.all(np.diff(t)==86400)
    years=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    assert np.unique(years).tolist()==list(range(2017,2022))
    E=(V==Y)&~B;J=(V!=Y)&B
    sub=[(k,idx,sum(1<<i for i in idx)) for k in range(1,8) for idx in combinations(range(7),k)]
    masks=np.arange(128,dtype=int)
    def outcomes(sel):
        y=Y[sel];b=B[sel];r=E[:,sel];h=J[:,sel];N=np.bincount(y,minlength=2);w=50/N
        base=float(w@np.bincount(y[b],minlength=2)); Q=(r.T*(1<<np.arange(7))).sum(axis=1)
        H=np.stack([np.bincount(Q[y==k],minlength=128) for k in range(2)])
        C={}
        for k,idx,num in sub:
            shares=np.bincount(y[np.any(r[list(idx)],axis=0)],minlength=2)
            np.testing.assert_array_equal(shares,H[:,(masks&num)!=0].sum(axis=1))
            C[num]=dict(cap=base+float(w@shares),repairs=shares.tolist())
        good=[(k,num) for k,idx,num in sub if C[num]['cap']>=60-1e-12]
        threshold=good[0][0] if good else None
        Hds={}
        for i,k in enumerate(HEADS):
           repairs=C[1<<i]['repairs'];harm=np.bincount(y[h[i]],minlength=2)
           Hds[k]=dict(ba=base+float(w@(np.array(repairs)-harm)),repair=repairs,harm=harm.tolist(),exclusive=H[:,1<<i].tolist())
        return C,dict(n=len(y),n_classes=N.tolist(),twin=base,all=C[127],min_heads=threshold,
            qualifying_min=[num for k,num in good if k==threshold],groups={k:C[sum(1<<i for i in j)] for k,j in GROUPS.items()},heads=Hds)
    F,result=outcomes(np.ones(len(t),bool));year={};caps=[]
    for yr in range(2017,2022):
        a,b=outcomes(years==yr);caps.append(a);year[yr]=b
    every=[(k,num) for k,idx,num in sub if all(C[num]['cap']>=60-1e-12 for C in caps)]
    n=every[0][0] if every else None
    print(json.dumps(dict(full=result,by_year=year,min_each_year=n,subsets_each_year=[num for k,num in every if k==n]),indent=2))
if __name__=="__main__":main(sys.argv[1])