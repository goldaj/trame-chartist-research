import csv, io, json, zipfile
from collections import Counter
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import read
H=3600
FIRST=1598918400
END=1640995200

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


import sys
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
SPLIT=1609459200
SEED=20261212
REFPIN='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'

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
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['CUT','real','gold','comp_add','comp_inter','comp_lag','comp_alone','real_inter'],out)),
           bands=[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(1,0),(2,0),(3,0),(4,0),(4,3),(4,5),(6,0),(7,0),(7,6)]])



import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from decimal import Decimal
D=86400
def day(x): return int(datetime.fromisoformat(x[:10]).replace(tzinfo=timezone.utc).timestamp())
def bp(s): return int(100*Decimal(s))
def rate_table(root):
    blob=(root/'2021.xml').read_bytes()
    m=(root/'method.csv').read_bytes()
    assert sha256(blob).hexdigest()=='ced2a83af9ec7767e341628f857c45d30797662460b9ff614afe911c35451004'
    assert sha256(m).hexdigest()=='d1111ffb985ea76a3291f0f006cca652c8f8126811e932182b507e2ce86f695d'
    one={}
    for e in ET.fromstring(blob).iter():
        a={k.tag.split('}')[-1]:k.text for k in e}
        if 'NEW_DATE' not in a or not a.get('TC_10YEAR'):continue
        d=day(a['NEW_DATE']);assert SPLIT<=d<END and d not in one
        one[d]=bp(a['TC_10YEAR'])
    first={}
    for r in csv.DictReader(m.decode('utf-8-sig').splitlines()):
        d=day(datetime.strptime(r['date'],'%m/%d/%Y').isoformat())
        assert d not in first
        first[d]=bp(r['real_hs_cmt_10yr'])
    common={d:r for d,r in first.items() if d>=SPLIT}
    subset={d:r for d,r in one.items() if d<=day('2021-09-30')}
    if common!=subset:
        raise ValueError(f'overlap mismatch: {len(common)} {len(subset)} {sum(subset.get(d)!=r for d,r in common.items())}')
    total={d:r for d,r in first.items() if d<SPLIT}|one
    t=np.array(sorted(total));v=np.array([total[d] for d in t])
    good=(np.diff(t)<=4*D)&~((t[:-1]<day('2021-12-06'))&(t[1:]>=day('2021-12-06')))
    return t[1:]+D+6*H,np.diff(v),good,len(common)
def features(o,ts,r,good,B,G):
    j=np.searchsorted(ts,o,side='right')-1
    v=np.clip(j,0,len(ts)-1)
    w=o-H
    x=np.array([G.get(i,np.nan) for i in w])
    z=np.array([G.get(i-D,np.nan) for i in w])
    b=np.array([B.get(i,np.nan) for i in w])
    d=r[v]; c=dc[v]
    ok=(j>=0)&good[v]&(o-ts[v]<4*D)&np.isfinite(x)&np.isfinite(z)&np.isfinite(b)
    if ok.any():assert (ts[v[ok]]<=o[ok]).all()
    return [d[:,None],x[:,None],np.c_[c,x],np.c_[c,x,c*x],np.c_[c,z,c*z],c[:,None],np.c_[d,x,d*x]],ok
if __name__=='__main__':
    aroot=Path(sys.argv[1]);groot=Path(sys.argv[2])
    ts,r,good,overlap=rate_table(aroot)
    nom={}
    for yr,pin in [(2020,'edcf1c8be9622f3cd92eb7de1847aefc3977e2118e2ff9af67f46614a5c306a7'),(2021,'1be57e49c63a99f6002431a1030c8fbe539b71066c3eaf14f9f58ddc34492cea')]:
        raw=(Path(sys.argv[3])/f'{yr}.csv').read_bytes()
        assert sha256(raw).hexdigest()==pin
        for line in csv.DictReader(raw.decode('utf-8-sig').splitlines()):
            t0=day(datetime.strptime(line['Date'],'%m/%d/%Y').isoformat())
            assert day(f'{yr}-01-01')<=t0<day(f'{yr+1}-01-01')
            if t0>=day('2020-10-01') and line['10 Yr']:
                assert t0 not in nom
                nom[t0]=bp(line['10 Yr'])
    ds=np.array(sorted(nom))
    np.testing.assert_array_equal(ds[1:]+D+6*H,ts)
    dc=np.diff([nom[t] for t in ds])-r
    G,pins=assets(groot,'PAXGUSDT')
    assert len(pins)==16
    G={tm:np.log(c/o) for tm,(o,c,_) in G.items() if min(o,c)>0 and np.isfinite((o,c)).all()}
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    B={i:np.log(c/o) for i,o,c in zip(t,a[:,0],a[:,3]) if i>=FIRST}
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
    F,keep=features(t[:-1][tr],ts,r,good,B,G)
    M,ok=features(et-H,ts,r,good,B,G)
    end=int(et[2000]-H)
    p,v=features(et[:2001]-H,ts[ts<=end],r[ts<=end],good[ts<=end],
                  {k:x for k,x in B.items() if k<=end-H},{k:x for k,x in G.items() if k<=end-H})
    np.testing.assert_array_equal(v,ok[:2001])
    for x,z in zip(p,M):np.testing.assert_array_equal(x[v],z[:2001][v])
    ytrain=(a[1:,3]>a[:-1,3])[tr][keep]
    Q=[q]
    for arm,(f,m) in enumerate(zip(F,M),1):
        sc=StandardScaler().fit(f[keep])
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(f[keep]),ytrain)
        g=q.copy()
        g[ok]=expit(logit(q[ok])+np.clip(lr.decision_function(sc.transform(m[ok]))-lr.intercept_[0],-1,1)*.25)
        Q.append(g)
        if arm==4:
            z=m[ok]; h0=pri[ok]; yy=y[ok]
            w=np.where(yy,.5/yy.sum(),.5/(~yy).sum())
            base=Q[0][ok]>h0; orig=g[ok]>h0
            print('baseline BA',100*float(w@(base==yy)),'nominal primary BA',100*float(w@(orig==yy)))
            for bp0 in (2,5,10):
                tests=[]
                for eps in (-bp0/1e4,bp0/1e4):
                    shape=np.c_[z[:,0],z[:,1]+eps,z[:,0]*(z[:,1]+eps)]
                    v=expit(logit(q[ok])+np.clip(lr.decision_function(sc.transform(shape))-lr.intercept_[0],-1,1)*.25)
                    tests.append(v>h0)
                a0,b0=tests
                stable=a0==b0
                assert ((orig==a0)|~stable).all()
                print('stress',bp0,'switchable',sum(~stable),'best',100*float(w@((a0==yy)|(b0==yy))),
                      'worst',100*float(w@((a0==yy)&(b0==yy))))

    assert keep.sum()==2117 and ok.sum()==8701
    dif=((Q[7][ok]>pri[ok])==y[ok]).astype(int)-((Q[0][ok]>pri[ok])==y[ok])
    assert sum(dif==1)==sum(dif==-1)==98
    print(json.dumps(dict(overlap=overlap,train=int(keep.sum()),pin_paxg=pins,
        all=score(et,y,pri,Q),matched=score(et[ok],y[ok],pri[ok],[g[ok] for g in Q])),sort_keys=True))