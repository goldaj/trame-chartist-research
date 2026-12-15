import csv, io, zipfile, json, hashlib, sys
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
H=3600; END=1640995200
root,pred=map(Path,sys.argv[1:3])
def read():
    book={}; pins={}
    for y in (2019,2020,2021):
        for m in range(1,13):
            f=root/f'BTCUSDT-1h-{y}-{m:02}.zip';b=f.read_bytes()
            h=Path(str(f)+'.CHECKSUM').read_text().split()[0].lower()
            assert hashlib.sha256(b).hexdigest()==h
            pins[f.name]=h
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                files=[k for k in z.namelist() if k.endswith('.csv')];assert len(files)==1
                for q in csv.reader(io.StringIO(z.read(files[0]).decode())):
                    if q[0].lower() in ('open_time','opentime'):continue
                    a,c=int(q[0]),int(q[6])
                    if a%(H*1000) or c!=a+H*1000-1: continue
                    t=(c+1)//1000; assert t<=END and t not in book
                    o,cl,v,n=float(q[1]),float(q[4]),float(q[7]),int(q[8])
                    if min(o,cl,v,n)>0: book[t]=(np.log(cl/o),v,n)
    return book,pins
pin={};rejected={}
def read_gold(root,s):
    out={}
    for y,m in [(2020,k) for k in range(9,13)]+[(2021,k) for k in range(1,13)]:
        f=root/f'{s}-1h-{y}-{m:02}.zip';b=f.read_bytes()
        ch=Path(str(f)+'.CHECKSUM').read_text().split()[0].lower()
        assert hashlib.sha256(b).hexdigest()==ch
        pin[f.name]=ch
        with zipfile.ZipFile(io.BytesIO(b)) as z:
            names=[k for k in z.namelist() if k.endswith('.csv')];assert len(names)==1
            for q in csv.reader(io.StringIO(z.read(names[0]).decode())):
                if not q[0].isdigit():continue
                a,c=int(q[0]),int(q[6]);assert a<1000*END
                if a%(H*1000) or c!=a+1000*H-1:
                    rejected[s,y]=rejected.get((s,y),0)+1;continue
                t=(c+1)//1000
                if t>=END:continue
                o,cl,hi,lo=map(float,(q[1],q[4],q[2],q[3]))
                assert t not in out and 0<lo<=min(o,cl)<=max(o,cl)<=hi
                out[t]=(cl,np.log(cl/o),np.log(hi/lo))
    return out
G=read_gold(Path(sys.argv[3]),'PAXGUSDT')
def token(t,b,G):
    bk=list(range(t-15*H,t,H))
    e=list(range(t-13*H,t,H))
    assert e[-1]==t-H and len(e)==13
    if not all(j in b for j in bk) or not all(j in G for j in e):return None
    r=np.array([b[j][0] for j in bk])
    p=np.array([G[j][0] for j in e]);q=np.floor(p+.5)
    assert np.min(q)>0
    def f(z):
        d=np.diff(np.log(z));return [d[-1],sum(d[-3:]),d.std()]
    return np.r_[r[-3:],np.mean(r[:12]),f(p[-7:]),f(q[-7:]),f(q[:7]),int(np.any(p[-7:]!=q[-7:]))]
z={k*H:(1800+k%8+.4,.002,2) for k in range(1,16)}
t0=16*H
np.testing.assert_equal(token(t0,z,z),token(t0,z,{**z,t0:(9999.,1,1)}))
assert token(t0,z,{k:v for k,v in z.items() if k!=5*H}) is None

b,pins=read()
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
j=np.load(pred);t=j['t']; o=t-H; y=j['y'].astype(bool); p=j['prior'];base=j['cut']
assert len(t)==43800 and max(t)<END and np.all(o%H==0) and np.all(np.diff(o)>0)
years=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
F=[token(k,b,G) if z>=2020 else None for k,z in zip(o,years)]
ok=np.array([v is not None for v in F]);tr=ok&(years==2020)&(t<1609459200)
X=np.asarray([v if v is not None else np.zeros(14) for v in F]);arms={'CUT':base}
for k,i in [('returns',[]),('native',range(4,7)),('uniform',range(7,10)),('lag',range(10,13))]:
    Z=X[:,[*range(4),*i]]
    sc=StandardScaler().fit(Z[tr]);m=LogisticRegression(C=.1,max_iter=500,tol=1e-10).fit(sc.transform(Z[tr]),y[tr])
    q=base.copy();a=m.predict_proba(sc.transform(Z[ok]))[:,1]
    q[ok]=expit(logit(np.clip(q[ok],1e-9,1-1e-9))+.25*(logit(np.clip(a,1e-9,1-1e-9))-logit(y[tr].mean())))
    arms[k]=q
out={'n_train':int(sum(tr)),'source_pins':pins|pin,'years':{}}
cut=int(np.datetime64('2021-08-26T06:00:00','s').astype(int))
for yr,m in [('year',years==2021),('pre',(years==2021)&(o-H<=cut)),('post',(years==2021)&(o-7*H>=cut))]:
    Y=y[m];th=p[m];hit0=(base[m]>th)==Y
    _,g=np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,W in arms.items():
        w=W[m];hit=(w>th)==Y;d=hit.astype(int)-hit0.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)
        R[k]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.mean((w-Y)**2)),fix=int(sum(d==1)),harm=int(sum(d==-1)),
                  pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),quantization_changes=int(sum(m&(X[:,13]>0))),scores=R)
print(json.dumps(out,indent=2))
