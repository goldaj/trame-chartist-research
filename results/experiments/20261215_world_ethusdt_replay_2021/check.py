from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import csv,io,zipfile,hashlib,sys,json
H=3600;D=24*H
START=1577836800; MID=1593561600; Y21=1609459200; END=1640995200
x0=Path(sys.argv[4]).read_text()
assert 'def x(t,book):' in x0 and '\nstart=next(' in x0
exec(compile('def x(t,book):'+x0.split('def x(t,book):',1)[1].split('\nstart=next(',1)[0],sys.argv[4],'exec'))
pins={}; bars={}; rejects={}
for yr in (2020,2021):
    for m in range(1,13):
        root=Path(sys.argv[1] if yr==2020 else sys.argv[3] if m==7 else sys.argv[2])
        p=root/f'ETHUSDT-1h-{yr}-{m:02}.zip';b=p.read_bytes()
        h,n=Path(str(p)+'.CHECKSUM').read_text().split();assert n.lstrip('*')==p.name and hashlib.sha256(b).hexdigest()==h
        pins[p.name]=h;rejects[p.name]=0
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            names=[s for s in z.namelist() if s.endswith('.csv')];assert len(names)==1
            r=csv.reader(io.StringIO(z.read(names[0]).decode()))
            for q in r:
                if q[0].lower() in ('opentime','open_time'):continue
                a,c=int(q[0]),int(q[6])
                if a%(H*1000) or c!=a+H*1000-1:
                    rejects[p.name]+=1;continue
                t=(c+1)//1000;assert START<t<=END and t not in bars
                op,cl=float(q[1]),float(q[4]);assert op>0 and cl>0
                bars[t]=(op,cl)
obs=[];X=[];Y=[]
for t in range(START,END-D,D):
    r=x(t,bars)
    if r is None or t not in bars or t+D not in bars:continue
    X.append(r);Y.append(bars[t+D][1]>bars[t][1]);obs.append(t)
X=np.asarray(X);y=np.asarray(Y);o=np.asarray(obs);tr=o+D<MID
assert sum(tr)==174
models={}
for k,Z in [('base',X[:,:3]),('duel',X[:,3:8]),('rotation',X[:,8:13])]:
    sc=StandardScaler().fit(Z[tr])
    lr=LogisticRegression(C=.1,max_iter=500,tol=1e-10,class_weight='balanced').fit(sc.transform(Z[tr]),y[tr])
    models[k]=sc,lr,Z
def verify(te):
    assert max(o[tr])+D<min(o[te])
    pred={k:lr.predict_proba(sc.transform(Z[te]))[:,1] for k,(sc,lr,Z) in models.items()}
    pred['persistence']=np.where(X[te,0]>0,.75,.25)
    pred['prevalence']=np.repeat(y[tr].mean(),int(sum(te)))
    Y=y[te]; obs=o[te]
    hit=(pred['base']>.5)==Y
    _,g=np.unique((obs+3*D)//(7*D),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    rng=np.random.default_rng(20261215)
    ix=rng.integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,p in pred.items():
        c=(p>.5)==Y;d=c.astype(int)-hit.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        R[k]=dict(ba=float((c[Y].mean()+c[~Y].mean())/2),brier=float(np.mean((p-Y)**2)),
            fix=int(sum(d==1)),harm=int(sum(d==-1)),
            pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    return dict(n=len(obs),weeks=len(den),up=int(sum(Y)),arms=R)
past=(o>=MID)&(o+D<Y21)
early=verify(past)
assert early['n']==180
for k,a in [('base',.5092592592592593),('duel',.5462962962962963),('rotation',.5069444444444444)]:
    assert abs(early['arms'][k]['ba']-a)<1e-12
check_case=int(np.min(o[o>=Y21]))
assert np.array_equal(x(check_case,bars),x(check_case,{**bars,check_case:(1e30,1e-9),check_case+H:(2e-40,4e40)}))
late=verify(o>=Y21)
print(json.dumps(dict(train=int(sum(tr)),replayed2020=early,monitor2021=late,rejected={k:v for k,v in rejects.items() if v},sha256=pins),indent=2))
