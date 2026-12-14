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
ht,hv,hp,hy=reference('H'); hq=hv>hp
def make(o):
 u=np.arange(o-86400,o,3600); j=np.searchsorted(ht,u)
 if np.any(j>=len(ht)) or not np.array_equal(ht[j],u):return None
 assert np.max(ht[j])==o-3600
 y,b=hy[j],hq[j];err=y.astype(int)-b.astype(int)
 return np.r_[y.reshape(4,6).mean(1),b.reshape(4,6).mean(1),err.reshape(4,6).mean(1),abs(err.reshape(4,6)).mean(1)]
def ba(p,y):return float(sum(np.mean(p[y==b]==b) for b in (0,1))/2)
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
 assert abs(actual-{'H':0.5580851792357008,'D':0.544516116054366}[h])<1e-10
 X=[];M=[]
 for i,o in enumerate(O):
    if n[i]==0:continue
    u=make(int(o))
    if u is not None:X.append(np.r_[n[i],abs(b[i]-p[i]),q[i],u]);M.append(i)
 X=np.array(X);M=np.array(M);Y=y[M];err=(y!=q)[M]; fit=t[M]<C; test=O[M]>=C
 w=.5/np.bincount(Y[fit].astype(int),minlength=2)[Y[fit].astype(int)]*fit.sum()
 ans=dict(n=int(ev.sum()),train=int(sum(fit)),support=int(sum(test)),ref=ba(q[ev],y[ev]),matched_majority=actual,arms={})
 for key,maxcol in (('native',3),('market_path',11),('closed_errors',19)):
    x=X[:,:maxcol]
    sc=StandardScaler().fit(x[fit])
    m=LogisticRegression(C=1,max_iter=500,tol=1e-8).fit(sc.transform(x[fit]),err[fit],sample_weight=w)
    prob=m.predict_proba(sc.transform(x[test]))[:,1];vals={}
    for v in (.50,.65):
       Q=q.copy();Q[M[test][prob>v]]^=True
       vals[v]=dict(ba=ba(Q[ev],y[ev]),repair=int(sum(ev&(Q==y)&(q!=y))),harm=int(sum(ev&(Q!=y)&(q==y))))
    ans['arms'][key]=dict(auc=float(roc_auc_score(err[test],prob)),brier=float(np.square(prob-err[test]).mean()),by_threshold=vals)
 return ans
print(json.dumps({h:run(h) for h in REF}))
