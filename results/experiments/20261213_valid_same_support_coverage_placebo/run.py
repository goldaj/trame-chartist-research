from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np
import hashlib,sys,json
H=3600
def y0(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def check(f,h):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
def sig(x):return 1/(1+np.exp(-x))
import csv,zipfile,io
from collections import defaultdict
def features(s):
    v=np.asarray([u[2] for u in s[3:]])
    r=np.sign(s[-1][1]-s[3][0]); side=np.sign(v)
    arm=side[0] if np.all(side==side[0]) and side[0]==-r and r else 0
    return [arm*abs(v).mean(),arm,r,v.mean(),(sum(u[2] for u in s[:3])/3) if arm else 0.]
assert features([(1,1,-.2)]*3+[(2,1,.3)]*3)==[.3,1.,-1.,.3,-.20000000000000004]
assert features([(1,1,0.)]*3+[(2,1,-.3)]*3)[:2]==[0,0]
def measure(t,y,a,b,p,q):
    E=np.column_stack(((~a&b)&~y,(a&~b)&~y,(~a&b)&y,(a&~b)&y))
    # a and b are correctness indicators rather than direction.
    r=E.sum(axis=0);n=np.array([(~y).sum(),y.sum()])
    effect=lambda r,n:50*((r[...,0]-r[...,1])/n[...,0]+(r[...,2]-r[...,3])/n[...,1])
    _,g=np.unique((t-4*24*H)//(168*H),return_inverse=True)
    sums=np.stack([np.bincount(g,weights=x,minlength=g.max()+1) for x in [*E.T,~y,y]],axis=1)
    rng=np.random.default_rng(17);z=sums[rng.integers(0,len(sums),size=(999,len(sums)))].sum(axis=1)
    CI=np.quantile(effect(z[:,:4],z[:,4:]),[.025,.975])
    ba=lambda a:50*(a[y].mean()+a[~y].mean())
    return dict(n=len(t),cut=ba(a),arm=ba(b),delta=float(effect(r,n)),CI95=CI.tolist(),repair_harm_by_negative_positive_class=r.tolist(),relative_brier_delta=float(np.mean((q-y)**2-(p-y)**2)))
def main(directory,base,index,horizon):
    root=Path(directory);files=sorted(root.glob('ETHBTC-1h-202[01]-*.zip.CHECKSUM'))
    assert len(files)==24 and hashlib.sha256(b''.join(x.read_bytes() for x in files)).hexdigest()=='bfde2dc009fd0e9b4b305abb10094818c52aa548347160ee8a13bb14c870047f'
    daily=horizon=='J1'; assert daily or horizon=='H1'
    R=24*H if daily else H
    check(base,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383' if daily else 'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')
    A={};dropped=0
    for f in files:
        p=root/f.stem;check(p,f.read_text().split()[0])
        with zipfile.ZipFile(p) as z, z.open(z.namelist()[0]) as b:
            for r in csv.reader(io.TextIOWrapper(b)):
                ms=int(r[0]); end=int(r[6]); V,B=(float(r[k]) for k in (5,9))
                if end-ms!=H*1000-1 or ms%(H*1000)!=0 or V<=0 or not 0<=B<=V:
                    dropped+=1;continue
                t=(end+1)//1000; assert y0(2020)<t<=y0(2022) and t not in A
                o,c,V,B=(float(r[k]) for k in (1,4,5,9));assert V>0 and 0<=B<=V
                A[t]=(o,c,2*B/V-1,V)
    check(index,'3b4d82d37097647047c15f90980872359fdfc4b4b933d82f728eb50cb2434d29')
    with np.load(base,allow_pickle=False) as f:t,y,prior,p=(f[k] for k in ('t','y','prior','additive' if daily else 'cut'))
    log=lambda p:np.log(p/(1-p))
    margin=abs(log(p)-log(prior));cutoff=np.quantile(margin[t<y0(2020)],.2)
    assert t.max()<y0(2022)
    keep=t>=y0(2021)
    t,y,prior,p=t[keep],y[keep].astype(bool),prior[keep],p[keep]
    assert len(t)==(365 if daily else 8760) and np.all(t%R==0)
    M=margin[keep]<cutoff; good=(p>prior)==y;w=np.where(y,50/y.sum(),50/(~y).sum())
    times=sorted(int(datetime.fromisoformat(x['nominal_utc']).timestamp()) for x in json.loads(Path(index).read_text())['rows'])
    def tic(o):
        j=np.searchsorted(times,o,side='left')-1
        return j>=0 and 0<o-times[j]<=(168 if daily else 72)*H
    def eth(o):
        d=list(range(o-(36 if daily else 6)*H,o,H))
        if not all(x in A for x in d):return False,False
        V=[A[x] for x in d]
        if daily:
            s=[]
            for j in range(0,36,6):
                z=V[j:j+6]
                # keep the native weighted volume when aggregating six hours
                s.append((z[0][0],z[-1][1],sum(v[2]*v[3] for v in z)/sum(v[3] for v in z)))
        else:s=[v[:3] for v in V]
        return True,bool(features(s)[0])
    rows=defaultdict(list)
    for i,o in enumerate(t-R):
        if M[i]:continue
        B=tic(o);eligible,C=eth(o)
        if not (B or eligible):continue
        D=datetime.fromtimestamp(int(o),tz=timezone.utc)
        rows[(D.month,D.weekday(),D.hour if not daily else 0)].append((i,bool(B or C)))
    e=np.where(good,0.,w)
    rng=np.random.default_rng(17); sums=np.zeros(999);n=ne=0;observed=0.;size=0;fixed=0
    for v in rows.values():
        idx=np.array([i for i,_ in v]);obs=np.array([i for i,m in v if m],dtype=int);k=len(obs)
        assert not M[idx].any()
        n+=k;ne+=int((~good[obs]).sum());observed+=float(e[obs].sum());size+=len(idx)
        if not k:continue
        if k==len(idx):fixed+=k
        for j in range(999):sums[j]+=e[rng.choice(idx,size=k,replace=False)].sum()
    print(json.dumps(dict(horizon=horizon,n=len(t),source_pool=size,strata=len(rows),fixed=fixed,active=n,
        observed_errors=ne,observed_mass=observed,cut=float(w@good),observed_ceiling=float(w@good)+observed,
        placebo_q05_q50_q95=np.quantile(sums,[.05,.5,.95]).tolist(),fraction_at_least_observed=float(np.mean(sums>=observed-1e-10))),indent=2))
if __name__=='__main__':main(*sys.argv[1:])
