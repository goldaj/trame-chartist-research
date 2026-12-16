import csv, io, json, zipfile, pathlib, sys, hashlib
import numpy as np
from fractions import Fraction
source=pathlib.Path(sys.argv[1])
archive=pathlib.Path(sys.argv[2])
def sha(b):return hashlib.sha256(b).hexdigest()
def stamp(d):return int(np.datetime64(d,'s').astype(int))
assert sha(archive.read_bytes())=='7b2d8d8bf1d4c45fe78a20b2fc875bd4caf32e1a583f47c9aef257f0e1270155'
with np.load(archive,allow_pickle=False) as d:t,o,y,prior,base,candidates,available=[d[k] for k in ('t','origin','y','pri','base','candidates','available')]
end=stamp('2022-01-01'); start=stamp('2020-09-01')
assert len(t)==1826 and (t<end).all() and (o<=t-86400).all() and (o>=available).all()
P={};pins={};rejected=0
for file in sorted(source.glob('PAXGUSDT-1h-202[01]-*.zip')):
    b=file.read_bytes(); pin=pathlib.Path(str(file)+'.CHECKSUM').read_text().split()[0].lower()
    assert sha(b)==pin; pins[file.name]=pin
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        assert len(z.namelist())==1
        for row in csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())):
            if row[0].lower() in {'open_time','opentime'}:continue
            u,v=int(row[0]),int(row[6])
            if u%3600000!=0 or v!=u+3599999:
                rejected+=1; continue
            tt=(v+1)//1000
            if start<=tt<end:
                assert tt not in P
                p=np.rint(float(row[4]));assert p>0
                P[tt]=p
assert len(pins)==16
def market(o,delay):
    hours=o[:,None]-3600-delay-3600*np.arange(24,-1,-1)
    assert (hours<=o[:,None]-3600).all()
    prices=np.asarray([[P.get(int(i),np.nan) for i in hh] for hh in hours])
    ok=np.isfinite(prices).all(1)
    r=np.diff(np.log(np.where(ok[:,None],prices,1)),axis=1)
    sq=np.sum(r*r,axis=1)
    E=np.divide(np.sum(np.sign(r)*r*r,axis=1),sq,out=np.zeros(len(r)),where=sq>0)
    return np.c_[r.sum(1),E,np.mean(r!=0,axis=1)],ok
fresh,a=market(o,0);lag,b=market(o,7*86400);ok=a&b
train=ok&(t<stamp('2020-12-12'))&(o>=start)
assert train.sum()>60
calendar=np.eye(7)[((o//86400)+3)%7]
def fit(X):
    mu=X[train].mean(0);sd=np.maximum(X[train].std(0),1e-8)
    Q=(X[train]-mu)/sd
    w=np.linalg.solve(Q.T@Q/len(Q)+.1*np.eye(Q.shape[1]),Q.T@(y[train]-base[train])/len(Q))
    test=ok&(t>=stamp('2021-01-01'))
    f=base.copy();f[test]=np.clip(base[test]+.25*((X[test]-mu)/sd)@w,0,1)
    return f,sha(np.r_[mu,sd,w].astype('<f8').tobytes())
pred={k:fit(x) for k,x in [('calendar',calendar),('fresh',np.c_[calendar,fresh]),('lag',np.c_[calendar,lag])]}
pred['TWIN']=base,None
model_hit=(candidates>prior)==y
bh=(base>prior)==y
oracle=bh|model_hit.any(0)
out={'source_checksums':pins,'rejected_bar_intervals':rejected,'train':int(train.sum()),'panels':{}}
for k,L in [('2021',t>=stamp('2021-01-01')),('2020-21',t>=stamp('2020-01-01'))]:
    Ns=[int(np.count_nonzero(L&(y==c))) for c in (0,1)]
    cnt=lambda Q:[int(np.count_nonzero(L&(y==c)&Q)) for c in (0,1)]
    def rate(Q):
        return sum(Fraction(m,2*n) for m,n in zip(cnt(Q),Ns))
    def deficit(Q):
        diff=Fraction(3,5)-rate(Q)
        if diff<=0:return 0
        n=0
        for wt,amount in sorted(zip([Fraction(1,2*k) for k in Ns],cnt(~Q)),reverse=True):
            for _ in range(amount):
                diff-=wt;n+=1
                if diff<=0:return n
        assert False
    tab={'n':int(L.sum()),'class_counts':Ns,'qualified_origins':int(np.count_nonzero(L&ok&(t>=stamp('2021-01-01')))),
         'oracle_base':float(rate(oracle)),'oracle_base_minimum_new':deficit(oracle),'arms':{}}
    for name,(p,sha0) in pred.items():
        h=(p>prior)==y
        tab['arms'][name]={'ba':float(rate(h)),'brier':float(np.mean((p[L]-y[L])**2)),
                          'repairs':cnt(h&~bh),'harms':cnt(~h&bh),'new':cnt(h&~oracle),'overlap':cnt(h&oracle&~bh),
                          'oracle_inc':float(rate(oracle|h)),'oracle_inc_minimum_new':deficit(oracle|h),
                          'direction_sha':sha((p[L]>prior[L]).tobytes()),'model_sha':sha0}
    out['panels'][k]=tab
assert abs(out['panels']['2020-21']['oracle_base']-.582748577723452)<1e-12
print(json.dumps(out,indent=2,sort_keys=True))
