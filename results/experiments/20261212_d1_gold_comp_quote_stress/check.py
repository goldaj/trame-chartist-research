import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight


H=3600
TRAIN_END=1483228800
def fit(a,y):
    norm=np.maximum(1,a.std(axis=0))
    mean=a.mean(axis=0)
    x=np.c_[np.ones(len(a)),(a-mean)/norm]
    w=np.linalg.solve(x.T@x/len(y)+np.diag([0]+[.1]*a.shape[1]), x.T@y/len(y))
    return dict(mean=mean,norm=norm,weights=w,prior=float(y.mean()))
def predict(f,model):
    return np.clip(np.c_[np.ones(len(f)),(f-model['mean'])/model['norm']]@model['weights'],0,1)
import csv,io,zipfile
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
    _,g=np.unique((t-DAY).astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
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
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['TWIN','real','gold','comp_add','comp_inter','comp_lag','comp_alone','real_inter'],out)),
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

def rolls(src):
    out={};cnt=0;last=0
    for tm in sorted(src):
        cnt=cnt+1 if tm-last==H else 1;last=tm
        if cnt>=24:
            o=src[tm-23*H][0];c=src[tm][1]
            if min(o,c)>0 and np.isfinite((o,c)).all():out[tm]=np.log(c/o)
    return out
if __name__=='__main__':
    check_midnight(1577836800)
    ts,r,good,overlap=rate_table(Path(sys.argv[1]))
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
    G,pins=assets(Path(sys.argv[2]),'PAXGUSDT')
    assert len(pins)==16
    G=rolls(G)
    t,a=read('H1',Path('input'),H)
    cap=int(np.searchsorted(t,END));t,a=t[:cap],a[:cap]
    pin=sha256(t.astype('<i8').tobytes()+a.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    B=rolls({i:(o,c) for i,o,c in zip(t,a[:,0],a[:,3]) if i>=FIRST})
    assert not rolls({i*H:(1.,1.) for i in range(24) if i!=10})
    td,p=daily(t-H,a[:,3]);tv,v=daily(t-H,a[:,4]);np.testing.assert_array_equal(td,tv)
    i=cohort(td);et=td[i+1];o=td[i];y=p[i+1,-1]>p[i,-1]
    np.testing.assert_array_equal(et,o+DAY);assert np.all(o%DAY==0)
    full=encode(td,p,i,v)['additive']
    fold=et<SPLIT-20*DAY;va=(et>=SPLIT)&(et<END)
    model=fit(full[fold],y[fold]);q=predict(full[va],model);pri=np.repeat(model['prior'],len(q))
    tr=fold&(o>=day('2020-10-01'))
    assert va.sum()==365
    F,keep=features(o[tr],ts,r,good,B,G)
    M,ok=features(o[va],ts,r,good,B,G)
    end=int(o[va][100])
    X,z=features(o[va][:101],ts[ts<=end],r[ts<=end],good[ts<=end],
                  {k:x for k,x in B.items() if k<=end-H},{k:x for k,x in G.items() if k<=end-H})
    np.testing.assert_array_equal(z,ok[:101])
    for u,b in zip(X,M):np.testing.assert_array_equal(u[z],b[:101][z])
    yy=y[va];ytr=y[tr][keep]
    Q=[q]
    for arm,(f,m) in enumerate(zip(F,M),1):
        sc=StandardScaler().fit(f[keep])
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(f[keep]),ytr)
        g=q.copy()
        g[ok]=expit(logit(q[ok])+np.clip(lr.decision_function(sc.transform(m[ok]))-lr.intercept_[0],-1,1)*.25)
        Q.append(g)
        if arm==4:
            z=m[ok]; h0=pri[ok]; ya=y[va][ok]
            w=np.where(ya,.5/ya.sum(),.5/(~ya).sum())
            base=Q[0][ok]>h0; orig=g[ok]>h0
            print('baseline BA',100*float(w@(base==ya)),'nominal primary BA',100*float(w@(orig==ya)))
            for bp0 in (2,5,10,50):
                tests=[]
                for eps in (-bp0/1e4,bp0/1e4):
                    shape=np.c_[z[:,0],z[:,1]+eps,z[:,0]*(z[:,1]+eps)]
                    v=expit(logit(q[ok])+np.clip(lr.decision_function(sc.transform(shape))-lr.intercept_[0],-1,1)*.25)
                    tests.append(v>h0)
                a0,b0=tests
                stable=a0==b0
                assert ((orig==a0)|~stable).all()
                print('stress',bp0,'switchable',sum(~stable),'best',100*float(w@((a0==ya)|(b0==ya))),
                      'worst',100*float(w@((a0==ya)&(b0==ya))))


    x=score(et[va],yy,pri,Q)
    assert keep.sum()==66 and ok.sum()==350
    assert abs(x['scores']['real_inter']['BA']-.54882)<1e-5
    assert keep.sum()==66 and ok.sum()==350
    print(json.dumps(dict(overlap=overlap,train=int(keep.sum()),pin_paxg=pins,
        all=x,matched=score(et[va][ok],yy[ok],pri[ok],[g[ok] for g in Q])),sort_keys=True))
