from valid_bitfinex_tied_first_passage import batch,sign
from collections import defaultdict,Counter
from decimal import Decimal as D
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from itertools import product
import argparse,json,numpy as np
YEARS=(2019,2020,2021)
HOURS=(1,7,13,19)
UTC=timezone.utc
PRED_SHA='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
def passage(data,end):
    T=defaultdict(list)
    for _,t,v,_ in data:
        if t<end:T[t].append(D(v))
    s=D(0);alive=True;possible=set()
    for t,W in sorted(T.items()):
        if alive:
            O,_=batch(s,W)
            possible.update((t,d) for d in O if d)
            alive=0 in O
        s+=sum(W)
    if not alive and len(possible)==1:
        return next(iter(possible))[1],sign(s)
    return 0,sign(s)
def gate(archive):
    expected={f'{y}{m:02}{d:02}T{h:02}' for y,m,d,h in product(YEARS,range(1,13),(4,14,24),HOURS)}
    cohort={};summary={}
    with ZipFile(archive) as z:
        ns=set(z.namelist());raw=z.read('manifest.json');m=json.loads(raw);found=set()
        assert len(ns)==len(z.namelist()) and m.keys()<=expected
        for k,r in m.items():
            f='windows/'+k+'.json'
            if f not in ns:continue
            found.add(f);X=z.read(f)
            assert r['valid'] and r['sha256']==sha256(X).hexdigest()
            t=int(datetime.strptime(k,'%Y%m%dT%H').replace(tzinfo=UTC).timestamp());Y=json.loads(X,parse_float=D)
            assert len(Y)==r['rows'] and len({u[0] for u in Y})==len(Y)
            assert all((t-17*60)*1000<=a[1]<(t-5*60)*1000 and a[2]!=0 and a[3]>0 for a in Y)
            cohort[k]=(t,Y)
        assert not {f for f in ns if f.startswith('windows/') and f.endswith('.json')}-found
    for y in YEARS:
        K=[k for k in cohort if k.startswith(str(y))];hh=Counter(int(k[-2:]) for k in K)
        d=len({k[:8] for k in K});m0=len({k[:6] for k in K})
        summary[y]=dict(windows=len(K),days=d,months=m0,hours=dict(hh),pass_year=len(K)>=100 and d>=24 and m0>=8 and min(hh[h] for h in HOURS)>=15)
    return cohort,dict(attempts=len(m),manifest_sha256=sha256(raw).hexdigest(),all_attempted=set(m)==expected,years=summary,admitted=set(m)==expected and all(x['pass_year'] for x in summary.values()))
def evaluate(cohort,p):
    assert sha256(p.read_bytes()).hexdigest()==PRED_SHA
    with np.load(p,allow_pickle=False) as g:
        tt=g['t'];assert tt.max()<1640995200 and np.all(np.diff(tt)>0)
        ref=g['cut']>g['prior'];y0=g['y'].astype(bool)
    cases=[];miss=0
    for k,(t,Y) in sorted(cohort.items()):
        i=np.searchsorted(tt,t+3600)
        if i>=len(tt) or tt[i]!=t+3600:miss+=1;continue
        X=[passage(Y,(t-lag*60)*1000) for lag in (5,10)]
        cases.append((int(k[:4]),t,i,*X))
    year=np.array([r[0] for r in cases]);origins=np.array([r[1] for r in cases]);I=np.array([r[2] for r in cases])
    bounds={}
    for lag,j in ((5,3),(10,4)):
        s=np.array([r[j] for r in cases]);H={}
        all_bools=[]
        for yy in (2019,2020,2021,'2020–21'):
            M=year>=2020 if yy=='2020–21' else year==yy
            y=y0[I[M]];b=ref[I[M]]
            assert np.any(y) and np.any(~y)
            A,B=s[M].T;shared=(A!=0)&(B!=0);opp=A*B<0
            dates=origins[M]//86400;_,day=np.unique(dates,return_inverse=True)
            K=day.max()+1;ix=np.random.default_rng(20261214).integers(K,size=(4096,K))
            w=lambda v:np.bincount(day,weights=v,minlength=K)[ix].sum(axis=1)
            assert np.all(w(y)>0) and np.all(w(~y)>0)
            def score(v,q):
                d=(v==y).astype(int)-(q==y).astype(int)
                return dict(BA=float((v[y].mean()+(~v[~y]).mean())/2),repair=int((d==1).sum()),harm=int((d==-1).sum()),CI95_delta=np.quantile(.5*(w(d*y)/w(y)+w(d*~y)/w(~y)),[.025,.975]).tolist())
            M0={}
            for name,m0 in (('native',np.ones(len(y),bool)),('shared',shared),('opposed',opp)):
                a=np.where(m0&(A!=0),A>0,b);c=np.where(m0&(B!=0),B>0,b)
                M0[name]=dict(first=score(a,b),terminal=score(c,b),first_vs_terminal=score(a,c))
            H[str(yy)]=dict(n=len(y),days=int(K),CUT=score(b,b)['BA'],first_count=int(np.count_nonzero(A)),terminal_count=int(np.count_nonzero(B)),shared=int(shared.sum()),opposed=int(opp.sum()),modes=M0)
        for k in (0,1):
            q=ref.copy();z=(s[:,k]!=0)&(year>=2020);q[I[z]]=s[z,k]>0
            all_bools.append(float((q[y0].mean()+(~q[~y0]).mean())/2))
        bounds[str(lag)]=dict(years=H,global_fallback_2020_21=all_bools)
    return dict(missing_cut_labels=miss,bounds=bounds)
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--verify',action='store_true');a.add_argument('--fixture',action='store_true');a.add_argument('archive',nargs='?');a.add_argument('--reference')
    args=a.parse_args()
    if args.fixture:
        assert passage([[1,1,'1.2',100],[2,2,'-2.4',90]],3)==(1,-1)
        assert passage([[1,1,'1.2',100],[2,1,'-2.4',90]],2)==(0,-1)
        assert passage([[1,1,'0.5',100],[2,2,'0.5',101]],2)==(0,0)
        assert passage([[1,1,'0.5',100],[2,2,'0.5',101]],3)==(1,1)
        print(json.dumps({'fixtures':4}));exit(0)
    cohort,status=gate(Path(args.archive))
    if args.verify:
        print(json.dumps(status,indent=2));exit(0)
    assert status['admitted'],status
    print(json.dumps(dict(gate=status,result=evaluate(cohort,Path(args.reference))),indent=2))
