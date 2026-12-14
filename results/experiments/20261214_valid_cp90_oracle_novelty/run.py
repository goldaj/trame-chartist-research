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
import runpy
C=1625097600
def run(h,script):
 t,b,p,y=reference(h); _,stem,_,_,step,menu=REF[h];q=b>p;O=t-step
 folder,kind,key,digest,step,_=REF[h]
 warm=t<1546300800; monitor=O>=1546300800
 V=[];M={};seen={np.packbits(q[warm]).tobytes(),np.packbits(~q[warm]).tobytes()}
 manifest=REG[h]['candidates'];maps=MAP[h]
 for row in sorted(manifest,key=lambda x:x['id']):
    i=row['id'];spec=maps.get(str(i))
    if spec is None:continue
    with open_p(f'{stem}{i:02d}/a/private_predictions.npz',row['sha256']) as z:
       assert np.array_equal(z['t'],t) and np.array_equal(z['base'],b) and np.array_equal(z['prior'],p)
       zf=z['adjustable'];margin=z['cross']-z[spec['key']]
       v=np.where(zf,margin>0,q)
       M[i]=v!=q
       m=np.packbits(v[warm]).tobytes()
       if m in seen or v[warm].min()==v[warm].max() or not (zf&warm&(margin!=0)).any():continue
       seen.update((m,np.packbits(~v[warm]).tobytes()));V.append(v!=q)
 assert len(V)=={'H':235,'D':209}[h]
 n=np.stack(V).sum(axis=0);ev=O>=C
 assert int(sum(monitor&(n==0)&(q!=y)))=={'H':2359,'D':25}[h]

 from datetime import datetime,time,timedelta
 from zoneinfo import ZoneInfo
 from pandas.tseries.holiday import USFederalHolidayCalendar
 from scipy.special import expit,logit
 from scipy.optimize import minimize
 import csv
 f=Path(sys.argv[4]);assert hashlib.sha256(f.read_bytes()).hexdigest()=="a5dd930f45cbdc8bb82392722f36228b61daf5152946eb6bfadb7ac6b4e13427"
 holiday={k.date() for k in USFederalHolidayCalendar().holidays('2017-01-01','2022-01-10')};holiday.add(datetime(2021,6,18).date())
 def work(d):return d.weekday()<5 and d not in holiday
 tz=ZoneInfo("America/New_York")
 def publish(d):
  for _ in range(2):
    d+=timedelta(days=1)
    while not work(d):d+=timedelta(days=1)
  return int(datetime.combine(d,time(13),tz).timestamp())
 rows=[];excluded=0
 with f.open() as s:
  for r in csv.DictReader(s):
   d=datetime.fromisoformat(r['date']).date();assert 2017<=d.year<=2021
   if not work(d):
    excluded+=sum(r[k]!='.' for k in ['DCPF3M','DCPN3M','RIFSPPAAAD90NB'])
    continue
   v=[float(r[k]) if r[k]!='.' else np.nan for k in ['DCPF3M','DCPN3M','RIFSPPAAAD90NB']]
   rows.append([publish(d),*v])
 rows=np.asarray(rows);P=rows[:,0];assert (np.diff(P)>0).all()
 j=np.searchsorted(P,O,side='right')-1;k=np.maximum(j,0); age=(O-P[k])/86400
 stay=(j>=0)&(age>=0)&(age< (1 if h=='H' else 3))
 F,N,D=rows[k,1:].T;fp,np0=rows[np.maximum(j-1,0),1:3].T
 fin=F-N; dif=fin-(fp-np0);dif[j<1]=np.nan
 vals={'financial_nonfinancial':fin[:,None],'financial_asset':(F-D)[:,None],
       'nonfinancial_asset':(N-D)[:,None],'availability_age':np.c_[age-.5,np.isfinite(F).astype(int)+np.isfinite(N)+np.isfinite(D)-2],
       'financial_change':dif[:,None]}
 lb=logit(np.clip(b,1e-10,1-1e-10))
 C0=np.bincount(y[monitor].astype(int),minlength=2);wt=.5/C0[y.astype(int)]
 W=(q!=y);miss=W&monitor&(n==0);ref=ba(q[monitor],y[monitor]);known=ref+float(sum(wt[W&monitor&(n>0)]))
 out=dict(monitor=int(sum(monitor)),reference=ref,oracle=known,unanimous_errors=int(sum(miss)),arms={}); cover={}
 for name,x in vals.items():
    use=stay&np.isfinite(x).all(1);A=warm&use;J=monitor&use
    X=x[A];mu=X.std(0);mu[mu==0]=1;X=X/mu;L=lb[A];Y=y[A]
    def loss(beta):
       l=L+X@beta
       return float(np.mean(np.logaddexp(0,l)-Y*l)+.01*(beta@beta)),X.T@(expit(l)-Y)/len(Y)+.02*beta
    fit=minimize(loss,np.zeros(X.shape[1]),method='BFGS',jac=True,tol=1e-8)
    assert fit.success or np.linalg.norm(fit.jac)<1e-6
    v=q.copy();mask=A|J;v[mask]=expit(lb[mask]+(x[mask]/mu)@fit.x)>p[mask]
    z=np.packbits(v[warm]).tobytes();admit=v[warm].min()!=v[warm].max() and z not in seen
    d=(v!=q)&monitor; u=d&miss if admit else np.zeros(len(t),dtype=bool)
    cover[name]=u
    out['arms'][name]=dict(train=int(sum(A)),matched=int(sum(J)),admit=bool(admit),ba=ba(v[monitor],y[monitor]),repairs=int(sum(d&W)),harms=int(sum(d&~W)),new_unique=int(sum(u)),new_weighted=float(sum(wt[u])))
 u=np.any(list(cover.values()),axis=0);v=np.any([x for k,x in cover.items() if k!='availability_age'],axis=0)
 out['union']={n:dict(n=int(sum(x)),weighted=float(sum(wt[x]))) for n,x in [('all',u),('content',v),('content_exclusive',v&~cover['availability_age'])]}
 return out
def ba(a,y):return float(sum(np.mean(a[y==v]==v) for v in (0,1))/2)
def arg(i,pin):
 f=Path(sys.argv[i]);assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
 return json.loads(f.read_bytes())
REG=arg(2,"872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e")
MAP=arg(3,"429317257f3be86c71fb95492bb82273b1572d8ff9285dee09d7f7ef9ada91c9")
print(json.dumps({h:run(h,'unused') for h in ('H','D')}))
