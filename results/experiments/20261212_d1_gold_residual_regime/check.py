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
    return dict(blocks=len(den),n=len(y),scores=dict(zip(['TWIN','add','gold_sign','residual_sign','old_residual_sign'],out)),
           bands=[np.quantile(b[k]-b[j],[.025,.975]).tolist() for k,j in [(3,0),(3,1),(3,2),(3,4)]])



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
    d=r[v]; q=b-x
    ok=(j>=0)&good[v]&(o-ts[v]<4*D)&np.isfinite(x)&np.isfinite(z)&np.isfinite(b)
    if ok.any():assert (ts[v[ok]]<=o[ok]).all()
    return [d[:,None],x[:,None],np.c_[d,x],np.c_[d,x,d*x],np.c_[d,z,d*z],np.c_[d,q],np.c_[d,q,d*q],z[:,None]],ok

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
    R=F[2][keep]; S=M[2][ok]
    slope=[]
    def resid(a,b):
        theta=np.linalg.lstsq(np.c_[np.ones(len(R)),R[:,0]],a,rcond=None)[0]
        slope.append(theta)
        return a-theta[0]-theta[1]*R[:,0],b-theta[0]-theta[1]*S[:,0]
    u,v=resid(R[:,1],S[:,1]);ol,ov=resid(F[7][keep,0],M[7][ok,0])
    x=[R,np.c_[R,np.sign(R[:,1])],np.c_[R,np.sign(u)],np.c_[R,np.sign(ol)]]
    z=[S,np.c_[S,np.sign(S[:,1])],np.c_[S,np.sign(v)],np.c_[S,np.sign(ov)]]
    assert len(set(sha256(a.tobytes()).hexdigest() for a in x))==4
    assert len(set(sha256(a.tobytes()).hexdigest() for a in z))==4
    assert keep.sum()==66 and ok.sum()==350
    assert np.max(et[tr][keep])<np.min(o[va])
    Q=[q]
    for f,m in zip(x,z):
        sc=StandardScaler().fit(f)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(f),ytr)
        g=q.copy()
        g[ok]=expit(logit(q[ok])+np.clip(lr.decision_function(sc.transform(m))-lr.intercept_[0],-1,1)*.25)
        Q.append(g)
    a=score(et[va],yy,pri,Q)
    assert abs(a['scores']['TWIN']['BA']-.55698)<1e-5
    print(json.dumps(dict(overlap=overlap,train=int(keep.sum()),pin_paxg=pins,
        slopes=[float(i[1]) for i in slope], changed_sign=int((np.sign(v)!=np.sign(S[:,1])).sum()),
        different_decisions=int(np.count_nonzero((Q[1]>pri)!=(Q[3]>pri))),
        matrix_sha=[[sha256(b.tobytes()).hexdigest() for b in a] for a in [x,z]],
        all=a,matched=score(et[va][ok],yy[ok],pri[ok],[g[ok] for g in Q])),sort_keys=True))
