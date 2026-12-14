import sys,json,hashlib
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score
PINS={"exotic720/a/private_predictions.npz":"fa4f97e82c733679fb4f3ad06e9b9d7014707ee7b4f72d3ed20a2721c48bdcc6","exotic765/a/private_predictions.npz":"82d581a392ceace1f81735e43d700841ef55452ae74f23c043c66919ff2793bc","exotic747/a/private_predictions.npz":"c26cabb28f6de861067447a670c9dd2b18072bac7fe25cc64cfe8485081c6f92","exotic435/a/private_predictions.npz":"f1c26f5a9a85ab0b57e44d4edac87ec6f308a7ae14e85b970744049546d01ed5","exotic752/a/private_predictions.npz":"fb566cefac90fe3f54240b847a5daf4646a7e05bb0c93728e195d72ea9a2d6cb","exotic653/a/private_predictions.npz":"ccd4dae83823e312939b1ecec9e535fea2f7c75a512e00a5eed978513ff12458","exotic596/a/private_predictions.npz":"e33745fe5fe921c5934b28749c80d3a03ed854b8fd300d5c371b81b62716f96b","exotic739/a/private_predictions.npz":"09eb1a33005589bf088834f6f2c1ebeb699b70c8b49443428945fd3b78b31bf1","exotic743/a/private_predictions.npz":"aeed65a236f766925c1e7bf5d74a4e71172f30e87f63165ac6565cbff86c2703","exotic735/a/private_predictions.npz":"4ba71de9334bba9cabc95755584cba6487bcdba251928b346bca42e0c005eaca","daily681/a/private_predictions.npz":"1efc21cd28a5a81d90494d7bc2fd70e981164b5b190140e6af0e05ad500f0fb0","daily550/a/private_predictions.npz":"b47fc857480740ff1fa8f5236e1cf98d1c0e9c70c0a984d9a1b452fbb222e76b","daily437/a/private_predictions.npz":"52220a58d397a298c18ac6553989d286c567601996d7d47fd160fbdda22c861b","daily635/a/private_predictions.npz":"ea499569821386969f0f9b02cc1975944aa64ac32a0f4d7ce33ab7bf41344bf9","daily532/a/private_predictions.npz":"db17b864e710383b5373df2f61e14cd3c5e40da476f5d314930afb08e5ba9c6c","daily612/a/private_predictions.npz":"8d21152919669918bd1c73b32ebdcc6f560a4baefcb030c9f24b7297fdd81bf5","daily703/a/private_predictions.npz":"5f444fe5e0470fc62f306a56e799473f3914f83324192b550340d01910ca3996","daily329/a/private_predictions.npz":"9fb4e8c9bcc82ced15a1becf877ea1c524d9a2ea5e31f5dad063a3555c1b7acc","daily589/a/private_predictions.npz":"3001147d20d7d96025c5a04cefb247836ab7238c3240da6dfdc77b1e3ad5c3a5","daily445/a/private_predictions.npz":"293010ba22c29de89b79fcba817047092f5a58662a9044d01f15337238b86a1a"}
R=Path(sys.argv[1]); C=1546300800; END=1640995200
REF={'H':('exotic54','exotic','cut','ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546',3600,[720,765,747,435,752,653,596,739,743,735]),'D':('daily39','daily','additive','2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383',86400,[681,550,437,635,532,612,703,329,589,445])}
def open_p(path,sha):
 f=R/path;assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
 return np.load(f)
def reference(h):
 z,stem,k,s,step,menu=REF[h]
 p=open_p(z+'/'+'private_predictions.npz',s);t=p['t']
 assert np.all(t<END) and np.all(t%step==0) and np.all(np.diff(t)>0)
 return t,p[k],p['prior'],p['y'].astype(bool)
import csv,io,zipfile
from decimal import Decimal
a,b=1577836800,END
C=1609459200
ix_start=a
def read(d,s):
    out={}; files=[]; discard=0
    for f in sorted((root/d).glob(s+'-fundingRate-20[0-2][01]-??.zip')):
        assert re.fullmatch(r'.*-(2020|2021)-\d\d.zip',f.name)
        h,n=Path(str(f)+'.CHECKSUM').read_text().split();assert n==f.name and sha(f)==h
        files.append([n,h])
        with zipfile.ZipFile(f) as q:
            rr=csv.DictReader(io.TextIOWrapper(q.open(q.namelist()[0])))
            for row in rr:
                m=int(row['calc_time']);grid=m//28800000*28800
                if not(m>=a*1000 and m<b*1000 and m-grid*1000<=60000 and int(row['funding_interval_hours'])==8):
                    discard+=1;continue
                assert grid not in out
                out[grid]=(m,Decimal(row['last_funding_rate']))
    assert len(files)==24,len(files)
    return out,dict(rows=len(out),discard=discard,files=files)

root=R;sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
import re
B,bm=read('funding_sources','BTCUSDT');E,em=read('ethfunding_sources','ETHUSDT')
def make(o):
 k=(o-3600)//28800*28800
 while k in B and k in E and max(B[k][0],E[k][0])+3600000>o*1000:k-=28800
 if not all(j in B and j in E for j in (k,k-28800,k-57600)):return None
 clock=max(B[k][0],E[k][0]); sec=(o*1000-clock)/1000
 if not 3600<=sec<=36000:return None
 b0,e0=B[k][1],E[k][1]; rel=[E[k-j][1]-B[k-j][1] for j in (0,28800,57600)]
 return np.r_[sec/3600,*[float(v)*10000 for v in (b0,e0,rel[0],rel[0]-rel[1],rel[0]-rel[2])]]
def ba(p,y):return float(sum(np.mean(p[y==b]==b) for b in (0,1))/2)
def uncertainty(origin,y,p,q):
 out={}
 d=(p==y).astype(int)-(q==y).astype(int)
 def balance(count,diff):return .5*np.sum(diff/count,axis=-1)
 u0=np.stack([y==v for v in (0,1)],axis=-1)
 observed=float(balance(u0.sum(axis=0),(u0*d[:,None]).sum(axis=0)))
 for tag,k in [('week',(origin+3*86400)//604800),('month',origin.astype('datetime64[s]').astype('datetime64[M]').astype(int))]:
    _,inv=np.unique(k,return_inverse=True)
    total=result=None
    n=int(inv.max()+1)
    ct=np.stack([np.bincount(inv,weights=y==v) for v in (0,1)],axis=1)
    dif=np.stack([np.bincount(inv,weights=d*(y==v)) for v in (0,1)],axis=1)
    ind=np.random.default_rng(202612140959).integers(n,size=(4096,n))
    pred=balance(ct[ind].sum(1),dif[ind].sum(1))
    omit=balance(ct.sum(0)-ct,dif.sum(0)-dif)
    out[tag]=dict(n=n,active=int(np.unique(inv[d!=0]).size),positive=int((dif.sum(1)>0).sum()),negative=int((dif.sum(1)<0).sum()),
                  low=float(np.quantile(pred,.05)),ci=np.quantile(pred,[.025,.975]).tolist(),omit=[float(omit.min()),float(omit.max())])
 return dict(delta=observed,by=out)
def run(h):
 t,b,p,y=reference(h); _,stem,_,_,step,menu=REF[h];q=b>p;O=t-step
 V=[]
 for i in menu:
    f=f'{stem}{i}/a/private_predictions.npz'
    with open_p(f,PINS[f]) as z:
       assert np.array_equal(z['t'],t) and np.array_equal(z['base'],b) and np.array_equal(z['prior'],p)
       key={720:'priors_frozen',635:'priors_frozen',765:'prior_relay',681:'prior_relay'}.get(i,'prior')
       V.append(np.where(z['adjustable'],z['cross']>z[key],q)!=q)
 n=np.stack(V).sum(axis=0); ev=O>=C
 actual=ba(q[ev]^(n[ev]*2>len(V)+1),y[ev])
 assert np.any(ev)
 X=[];M=[]
 for i,o in enumerate(O):
    if n[i]==0:continue
    u=make(int(o))
    if u is not None:X.append(np.r_[n[i],abs(b[i]-p[i]),q[i],u]);M.append(i)
 X=np.array(X);M=np.array(M);Y=y[M];err=(y!=q)[M]; fit=(O[M]>=ix_start)&(t[M]<C); test=O[M]>=C
 w=.5/np.bincount(Y[fit].astype(int),minlength=2)[Y[fit].astype(int)]*fit.sum()
 ans=dict(n=int(ev.sum()),train=int(sum(fit)),support=int(sum(test)),ref=ba(q[ev],y[ev]),matched_majority=actual,arms={})
 for key,maxcol in (('native',3),('age',4),('funding',9)):
    x=X[:,:maxcol]
    sc=StandardScaler().fit(x[fit])
    m=LogisticRegression(C=1,max_iter=500,tol=1e-8).fit(sc.transform(x[fit]),err[fit],sample_weight=w)
    prob=m.predict_proba(sc.transform(x[test]))[:,1];vals={}
    for v in (.50,.65):
       Q=q.copy();Q[M[test][prob>v]]^=True
       if h=='H' and key=='funding' and v==.5:ans['robust']=uncertainty(O[ev],y[ev],Q[ev],q[ev])
       vals[v]=dict(ba=ba(Q[ev],y[ev]),repair=int(sum(ev&(Q==y)&(q!=y))),harm=int(sum(ev&(Q!=y)&(q==y))))
    ans['arms'][key]=dict(auc=float(roc_auc_score(err[test],prob)),brier=float(np.square(prob-err[test]).mean()),by_threshold=vals)
 return ans
x=run('H');assert abs(x['arms']['funding']['by_threshold'][.5]['ba']-.5385344612431281)<1e-12;print(json.dumps(x['robust']))
