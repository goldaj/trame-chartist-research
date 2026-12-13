import sys,hashlib,json
from pathlib import Path
import numpy as np,pandas as pd
from scipy.special import expit,logit
from scipy.optimize import brentq
def dig(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def signs(x):
    return np.where(np.abs(x)>=.0005,np.sign(x),0).astype(int)
def last(x):
    w=np.flatnonzero(x)
    return 0. if not len(w) else x[w[-1]]/(len(x)-w[-1])
def confirmed(x):
    return np.r_[0,np.where(x[1:]==x[:-1],x[1:],0)]
assert confirmed(np.array([1,1,0,-1,-1])).tolist()==[0,1,0,0,-1]
def arms(x):
    return [last(confirmed(x)),last(x),last(confirmed(x[::-1]))]
def ba(C,Y):
    return 50*(C[Y].mean(axis=0)+C[~Y].mean(axis=0))
def run(ref,pins):
    assert dig(ref)=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(ref) as f:t,y,p,cut=(f[k] for k in ('t','y','prior','cut'))
    assert t.max()<1640995200 and all(np.diff(t)>0)
    base=dict(zip(t,zip(y,logit(cut)-logit(p))))
    cases=[]; expected={}
    P={str(Path(f)):h for h,f in map(str.split,Path(pins).read_text().splitlines())}
    for year in range(2017,2022):
        a=f'binance_minute_5/BTCUSDT-1m-{year}-11.zip';b=f'input/BTCUSD_bitstamp_1min_{year}.csv.gz'
        assert dig(a)==P[a] and dig(b)==P[b]
        u=pd.read_csv(a,header=None,usecols=[0,1,4,6]); s=pd.read_csv(b,usecols=['datetime_utc','open','close'])
        assert ((u[6]-u[0])==59999).all() and (u[0]%60000==0).all()
        ut=u[0].to_numpy()//1000
        st=pd.to_datetime(s.datetime_utc,utc=True).astype('int64').to_numpy()//10**9
        assert np.all(np.diff(ut)>0) and np.all(np.diff(st)>0)
        assert np.all((u[1]>0)&(u[4]>0)) and np.all((s.open>0)&(s.close>0))
        U=pd.Series(signs(np.log(u[4]/u[1])),index=ut)
        S=pd.Series(signs(np.log(s.close/s.open)),index=st)
        both=pd.concat([U,S],axis=1,keys=['u','s'],join='inner')
        V={i:int(v) if v*w==-1 else 0 for i,v,w in both.itertuples()}
        start=int(pd.Timestamp(f'{year}-11-01',tz='UTC').timestamp()); end=start+30*86400
        expected[year]=(end-start)//3600-1
        for o in range(start+3600,end,3600):
            if o+3600 not in base:continue
            w=[V.get(i) for i in range(o-17*60,o-5*60,60)]
            if None in w:continue
            y0,b0=base[o+3600]
            cases.append([year,o//86400,y0,b0,*arms(np.array(w))])
    A=np.array(cases); Y=A[:,2].astype(bool); B=A[:,3];X=A[:,4:]; tr=A[:,0]<=2019
    coeff=[]
    for x in X.T:
        u=x[tr]; y=Y[tr].astype(int);b=B[tr]
        coeff.append(brentq(lambda w:u@(expit(b+w*u)-y)+2*w,-1000,1000))
    C=(np.column_stack([B,B[:,None]+X*np.array(coeff)])>0)==Y[:,None]
    rng=np.random.default_rng(1213); keys=['cut','persist','no_guard','reverse'];out={}
    for k in [2020,2021,'all']:
        m=(~tr if k=='all' else A[:,0]==k); c=C[m];u=Y[m]; d=A[m,1]; bs=ba(c,u)
        row=dict(n=int(m.sum()),active=dict(zip(keys[1:],np.count_nonzero(X[m],axis=0).tolist())),ba=dict(zip(keys,bs)),
            repairs=dict(zip(keys,np.count_nonzero(c&~c[:,[0]],axis=0).tolist())),
            harms=dict(zip(keys,np.count_nonzero(~c&c[:,[0]],axis=0).tolist())))
        if k!='all':
            days=np.unique(d); vals=[]
            for draw in rng.choice(days,(2000,len(days))):
                ix=np.concatenate([np.flatnonzero(d==i) for i in draw])
                v=ba(c[ix],u[ix]);vals.append(v[1]-v[[0,2,3]])
            row['ci95_persist_minus_cut_guardless_reverse']=np.percentile(vals,[2.5,97.5],axis=0).T.tolist()
        out[k]=row
    print(json.dumps(dict(expected=expected,train=int(tr.sum()),per_year={k:int((A[:,0]==k).sum()) for k in expected},coeff=coeff,results=out),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
