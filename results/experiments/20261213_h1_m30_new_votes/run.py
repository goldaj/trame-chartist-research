import csv,gzip
from datetime import datetime
import traceback
from hashlib import sha1,sha256
import json,sys
from pathlib import Path
import numpy as np
from research.s3r_exotic import cut
from research.s3r_exotic.dr8 import H1,SOURCE,cohort,month,confusion,ba
from research.s3r_exotic.orbit import fields,ridge
from research.s3r_exotic.tide import clock
from research.s3r_exotic.pivot import describe as pivot
from research.s3r_exotic.cushion import describe as cushion
DATA=Path('input')
END=int(np.datetime64('2017','s').astype(int))
# Source manifest Git blob eefb774ac797ba4bf37eb258ccdaa8108d113973.
M={"BTCUSD_bitstamp_1min_2012.csv.gz":[1542568,"39ade7cebcf9e1f0455e8598cc24111d70533cd7"],"BTCUSD_bitstamp_1min_2013.csv.gz":[4534716,"702a919a687efa81d022a5dc263598568f613262"],"BTCUSD_bitstamp_1min_2014.csv.gz":[5876556,"1543afbd3038f76fea6a4f56a39d3e74d7268943"],"BTCUSD_bitstamp_1min_2015.csv.gz":[5604297,"bac49cf7a111520c729f325e0cd2f57233032ecc"],"BTCUSD_bitstamp_1min_2016.csv.gz":[5151558,"834ec1fc110bc037009a506b4b717de5326cdb89"]}
def records(paths,step):
    t=[]; p=[]; v=[]
    for path in paths:
        with gzip.open(path,'rt',encoding='utf-8',newline='') as f:
            r=csv.reader(f)
            assert next(r)[:6]==['datetime_utc','open','high','low','close','volume']
            for row in r:
                dt=int(datetime.fromisoformat(row[0]).timestamp())
                if dt>=END:break
                assert row[0].endswith('+00:00') and dt%step==0 and (not t or t[-1]<dt)
                t.append(dt);p.append(float(row[4]))
                if step==H1:v.append(float(row[5]))
    vals=np.asarray(p)
    assert np.isfinite(vals).all() and (vals>0).all()
    return np.asarray(t),vals,np.asarray(v)
cut.check()
src=DATA/'BTCUSD_bitstamp_hourly_2012-2026.csv.gz'
assert sha256(src.read_bytes()).hexdigest()==SOURCE
assert len(M)==5
for s,(n,h) in M.items():
    data=(DATA/s).read_bytes()
    assert len(data)==n and sha1(f'blob {n}\0'.encode()+data).hexdigest()==h
ts,price,vol=records([src],H1)
mt,mp,_=records([DATA/n for n in sorted(M)],60)
j,k,has=cohort(ts,price,vol)
keep=has&(ts[j]+2*H1<END)
j,k=j[keep],k[keep]
t=ts[j]+2*H1
y=price[k]>price[j]
assert np.all(ts[k]+H1==t) and t.max()<END
x=1e4*np.diff(np.log(price[j[:,None]+np.arange(-20,1)]),axis=1)
hour=np.c_[fields(x,4),clock(t-H1)[:,:4]]
pv,usable=pivot(ts[j],price[j],mt,mp)
f,mask=cushion(ts[j],price[j],mt,mp)
assert np.array_equal(mask,usable)
b=f['cushion']
block=np.c_[b[:,:15].reshape(len(t),3,5)[:,:,:3].reshape(len(t),9),b[:,-1:]]
F=np.c_[hour,pv['whole'],block]
q=np.zeros(len(t),bool); q[:8760]=True
mr=cut.align(ts[j],mt,mp)
assert np.array_equal(cut.suffix(t,b,mr,q,~q)[0]['cut'],block)
P=Path('tmp-h1-cut-pre2017/a.npz')
hh=sha256()
with np.load(P) as z:
    for key in ('t','y','prior','cut'):
        hh.update(key.encode());hh.update(z[key].tobytes())
    assert hh.hexdigest()=='47900572aa3a52c0a0f185d316a85e720b84fd48867b49639f3389481a066d37'
    at,ay,ap,aq=(z[k] for k in ('t','y','prior','cut'))
u=t[:,None]-60*np.array([61,31,1])
g=np.minimum(np.searchsorted(mt,u),len(mt)-1)
ok=(mt[g]==u).all(1)&(np.diff(g,axis=1)==30).all(1)
ok&=(mp[g[:,0]]==price[j])&(mp[g[:,2]]==price[k])
norm=np.maximum(np.abs(x).sum(axis=1),1)
a=1e4*np.log(mp[g[:,1]]/mp[g[:,0]])/norm
b=1e4*np.log(mp[g[:,2]]/mp[g[:,1]])/norm
assert np.array_equal((a[ok]+b[ok])>1e-12,y[ok])
def learn(X,E,y):
    norm=np.maximum(1,X.std(axis=0));mean=X.mean(axis=0)
    a=np.c_[np.ones(len(X)),(X-mean)/norm]
    z=np.c_[np.ones(len(E)),(E-mean)/norm]
    fit=np.linalg.solve(a.T@a/len(a)+np.diag([0]+[.1]*X.shape[1]),a.T@y/len(a))
    return a@fit,z@fit
def prob(m,a,b):
    joint=1-np.searchsorted(np.sort(a+b),1e-12-m,side='right')/len(a)
    k=np.searchsorted(np.sort(b),1e-12-m[:,None]-a[None,:],side='right')
    ind=1-k.mean(1)/len(a)
    return joint,ind
month_id=month(t)
cols=['cut','joint','independent','increment','direct']
def replay():
    pred={k:[] for k in cols}; pri=[];ix=[];fits=[];max_error=0.
    for uh in np.unique(month_id[t>=int(np.datetime64('2016','s').astype(int))]):
        start=int(uh.astype('datetime64[s]').astype(int))
        before=t<start-20*H1; tr=before&ok;ev=month_id==uh
        assert np.all(ok[ev]) and t[tr].max()+20*H1<t[ev].min()
        iref=np.searchsorted(at,t[ev]); assert np.array_equal(at[iref],t[ev]) and np.array_equal(ay[iref],y[ev])
        prior=np.full(ev.sum(),y[before].mean());assert np.array_equal(ap[iref],prior)
        q=aq[iref]
        assert np.array_equal(q,ridge(F[before],F[ev],y[before]))
        ra,pa=learn(F[tr],F[ev],a[tr]);rb,pb=learn(F[tr],F[ev],b[tr])
        _,direct_mean=learn(F[tr],F[ev],(a+b)[tr])
        max_error=max(max_error,float(np.abs(pa+pb-direct_mean).max()))
        assert max_error<1e-12
        sel=((2*np.arange(512)+1)*int(tr.sum()))//1024
        assert len(np.unique(sel))==512
        jprob,wprob=prob(pa+pb,(a[tr]-ra)[sel],(b[tr]-rb)[sel])
        for k,v in zip(cols,(q,jprob,wprob,np.clip(q+.25*(jprob-wprob),0,1),ridge(F[tr],F[ev],y[tr]))):
            pred[k].append(v)
        pri.append(prior);ix.append(np.flatnonzero(ev));fits.append([int(before.sum()),int(tr.sum())])
    return {k:np.concatenate(v) for k,v in pred.items()},np.concatenate(pri),np.concatenate(ix),fits,max_error
out,pri,ii,fits,err=replay();re,_,_,_,_=replay()
assert all(np.array_equal(out[k],re[k]) for k in out)
truth=y[ii]; assert len(truth)==8784
d0=out['cut']>pri
def metrics(z):
    d=z>pri
    repair=(d!=d0)&(d==truth)
    harm=(d!=d0)&(d!=truth)
    return dict(ba=float((d[truth].mean()+(~d[~truth]).mean())/2),brier=float(np.mean((z-truth)**2)),repair=int(repair.sum()),harm=int(harm.sum()))
src=Path('exotic719/a/private_predictions.npz')
assert sha256(src.read_bytes()).hexdigest()=='3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e'
with np.load(src) as z:
    ix=np.searchsorted(z['t_train'],t[ii])
    assert np.array_equal(z['t_train'][ix],t[ii]) and np.array_equal(z['y_train'][ix],truth)
    ranks=z['ranks'][ix]; rp=z['prior_train'][ix]
d1=ranks>rp
agree=d0==d1
base_wrong=d0!=truth
def w(ok):return float((ok[truth].mean()+ok[~truth].mean())/2)
new={k:(out[k]>pri)!=d0 for k in ('joint','independent','increment')}
def scores(g):
    survive=g&agree
    repair={k:survive&v&base_wrong for k,v in new.items()}
    old=g&~agree&base_wrong
    return dict(n=int(g.sum()),agreements=int(survive.sum()),old_repairs=int(old.sum()),old_oracle=metrics(out['cut'])['ba']+w(old),
        arms={k:dict(repair=int(repair[k].sum()),harm=int((survive&v&~base_wrong).sum()),
                    gain=w(repair[k])-w(survive&v&~base_wrong), oracle=metrics(out['cut'])['ba']+w(old|repair[k])) for k,v in new.items()},
        joint_independent_shared=int((repair['joint']&repair['independent']).sum()))
low=np.abs(out['cut']-pri)<=.01
strong=np.abs(ranks-rp)>=.02
print(json.dumps(dict(n=len(ii),base=metrics(out['cut']),result={k:scores(g) for k,g in [('all',np.ones(len(ii),bool)),('weak',low),('strong',strong),('both',low&strong)]}),sort_keys=True))
