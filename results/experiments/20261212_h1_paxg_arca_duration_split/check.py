import json
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
from research.token_grammar.wickchoir import read
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
H=3600
FIRST=1598918400
import csv,io,zipfile
D=86400
END=1640995200
SPLIT=1609459200
SEED=20261212
REFPIN='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
def day(x):return int(datetime.fromisoformat(x[:10]).replace(tzinfo=timezone.utc).timestamp())
def score(t,y,prior,pred):
    _,g=np.unique(((t-H)//86400+3)//7,return_inverse=True)
    stats=[]
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],1)
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    base=(pred[0]>prior)==y
    out=[]
    for q in pred:
        hit=(q>prior)==y
        stats.append(np.stack([np.bincount(g,weights=hit&~y),np.bincount(g,weights=hit&y)],1))
        out.append(dict(BA=float(w@hit),Brier=float(np.mean((q-y)**2)),fixes=int((hit&~base).sum()),harms=int((base&~hit).sum())))
    ix=np.random.default_rng(SEED).integers(len(den),size=(2000,len(den)))
    count=den[ix].sum(1)
    ok=(count>0).all(1)
    b=(np.asarray(stats)[:,ix[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['CUT','calendar','recent','full','split','lag'],out)),
           bands=[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(4,0),(4,1),(4,3),(4,5)]])

def assets(folder,symbol):
    out={};pins={}
    for path in sorted(folder.glob(symbol+'-1h-202[01]-*.zip')):
        data=path.read_bytes()
        pin=Path(str(path)+'.CHECKSUM').read_text().split()[0].lower()
        assert sha256(data).hexdigest()==pin
        pins[path.name]=pin
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            assert len(z.namelist())==1
            r=csv.reader(io.StringIO(z.read(z.namelist()[0]).decode()))
            for row in r:
                if row[0].lower() in ('open_time','opentime'): continue
                start,end=int(row[0]),int(row[6])
                t=(end+1)//1000
                if not FIRST<=t<END:continue
                if start%(H*1000) or end!=start+H*1000-1:continue
                assert t not in out
                out[t]=tuple(float(row[i]) for i in [1,4,5])
    assert pins
    return out,pins

from datetime import datetime,date,timedelta,timezone
from zoneinfo import ZoneInfo
from collections import Counter
import bisect
D=86400
H=3600
DAY=timedelta(days=1)
UTC=timezone.utc
NY=ZoneInfo('America/New_York')
STARTDATE=date(2020,9,1);ENDDATE=date(2022,1,1)
OFF={date.fromisoformat('2021-'+s) for s in ('01-01','01-18','02-15','04-02','05-31','07-05','09-06','11-25','12-24')}
HALF={date(2021,11,26),date(2020,11,27),date(2020,12,24)}
OFF.update(date.fromisoformat(x) for x in ('2020-09-07','2020-11-26','2020-12-25'))
def stamp(d,h,zone):return int(datetime(d.year,d.month,d.day,h,tzinfo=zone).timestamp())

def calendar():
    out=[];d=STARTDATE
    while d<ENDDATE:
        if d.weekday()<5 and d not in OFF:
            out.append(stamp(d,13 if d in HALF else 16,NY))
        d+=DAY
    return np.array(out)
def interval(G,a,b):
    if b<=a or (b-a)%H: return None
    vals=[G.get(t,(0,0))[1] for t in range(int(a),int(b)+H,H)]
    if not vals or min(vals)<=0 or not np.isfinite(vals).all():return None
    k=max(0,len(vals)-25)
    old=np.log(vals[k]/vals[0]); recent=np.log(vals[-1]/vals[k])
    assert abs(old+recent-np.log(vals[-1]/vals[0]))<1e-12
    return ((b-a)/H,old,recent)

def feats(o,s,G):
    j=np.searchsorted(s,o-H,side='right')-1
    k=np.clip(j,0,len(s)-1)
    l=np.searchsorted(s,o-H-7*D,side='right')-1
    old=np.clip(l,0,len(s)-1)
    x=np.array([G.get(i,(np.nan,)*3) for i in s[k]])
    z=np.array([G.get(i,(np.nan,)*3) for i in s[old]])
    ok=(j>=1)&(l>=1)&np.isfinite(x).all(1)&np.isfinite(z).all(1)
    assert np.all(s[k[ok]]<=o[ok]-H) and np.all(s[old[ok]]<=o[ok]-H-7*D)
    cal=np.c_[(o-s[k])/H,x[:,0],np.eye(7)[((s[k]//D)+3)%7]]
    return [cal,np.c_[cal,x[:,2]],np.c_[cal,x[:,1]+x[:,2]],np.c_[cal,x[:,1:]],np.c_[cal,z[:,1:]]],ok,k
def run():
    gs,pins=assets(Path('gold803/source'),'PAXGUSDT')
    assert len(pins)==16
    s=calendar()
    G={b:f for a,b in zip(s,s[1:]) if (f:=interval(gs,a,b)) is not None}
    assert interval({i*H:(1.,1.) for i in range(25) if i!=10},0,24*H) is None
    assert stamp(date(2021,11,26),13,NY) in s and stamp(date(2021,11,26),16,NY) not in s
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    ref=Path('exotic54/private_predictions.npz')
    assert sha256(ref.read_bytes()).hexdigest()==REFPIN
    rr=np.load(ref,allow_pickle=False)
    et,y,pri,q=(rr[k] for k in ('t','y','prior','cut'))
    assert len(y)==43800 and et.max()<END
    m=et-H>=SPLIT;et,y,pri,q=(x[m] for x in (et,y,pri,q))
    i=np.searchsorted(t,et)
    np.testing.assert_array_equal(t[i-1]+H,et)
    np.testing.assert_array_equal(t[i],et)
    np.testing.assert_array_equal(y,a[i,3]>a[i-1,3])
    tr=(t[1:]<SPLIT-D)&(t[:-1]>=day('2020-10-01'))&(np.diff(t)==H)
    F,keep,kt=feats(t[:-1][tr],s,G)
    M,ok,k=feats(et-H,s,G)
    end=int(et[2000]-H)
    K,kk,_=feats(et[:2001]-H,s[s<=end-H],{x:v for x,v in G.items() if x<=end-H})
    np.testing.assert_array_equal(kk,ok[:2001])
    for u,v in zip(K,M):np.testing.assert_array_equal(u[kk],v[:2001][kk])
    ytrain=(a[1:,3]>a[:-1,3])[tr][keep]
    Q=[q]
    for f,m in zip(F,M):
        sc=StandardScaler().fit(f[keep])
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(f[keep]),ytrain)
        g=q.copy()
        g[ok]=expit(logit(q[ok])+np.clip(lr.decision_function(sc.transform(m[ok]))-lr.intercept_[0],-1,1)*.25)
        Q.append(g)
    dur=np.array([G[s[i]][0] if s[i] in G else 0 for i in k])
    by={}
    for name,m in [('over24',ok&(dur>24)),('upto24',ok&(dur<=24))]:
        by[name]=score(et[m],y[m],pri[m],[g[m] for g in Q])
    print(json.dumps(dict(length=by,train=int(keep.sum()),train_editions=len(np.unique(kt[keep])),eval_editions=len(np.unique(k[ok])),
        all=score(et,y,pri,Q),matched=score(et[ok],y[ok],pri[ok],[g[ok] for g in Q])),sort_keys=True))
if __name__=='__main__':run()