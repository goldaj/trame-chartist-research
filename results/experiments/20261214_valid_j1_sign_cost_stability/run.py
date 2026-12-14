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

 W=q!=y; e=n>0; classes=y.astype(int)
 assert h=='D'
 first=warm&(t<1514764800); second=warm&(O>=1514764800)
 thresholds=np.unique(np.quantile(n[first&e],[.2,.4,.6,.8]))
 code=np.searchsorted(thresholds,n,side='right')*2+q.astype(int)
 ratios=np.bincount(classes[warm],minlength=2)/sum(warm)
 base=ba(q[monitor],y[monitor]);J=np.flatnonzero(e&monitor); groups=O[J].astype('datetime64[s]').astype('datetime64[M]').astype(int)*2+q[J]; rows=np.unique(groups)
 rng=np.random.default_rng(141139); zcrit=1.6448536269514722
 def lo(good,total):
  if not total:return 0.
  x=good/total;z=zcrit
  return (x+z*z/(2*total)-z*np.sqrt((x*(1-x)+z*z/(4*total))/total))/(1+z*z/total)
 cells={}
 for a in range((len(thresholds)+1)*2):
  R0=e&(code==a);counts=[(int(sum(R0&g)),int(sum(R0&g&W))) for g in (warm,first,second)]
  p0=float(ratios[1-(a%2)])
  totals=[k[0] for k in counts]; means=[k[1]/k[0] if k[0] else 0 for k in counts]; lower=[lo(k[1],k[0]) for k in counts]
  cells[a]=dict(train=totals,means=means,lower=lower,required=p0,monitor=int(sum(R0&monitor)))
 out=dict(n=int(sum(monitor)),contested=int(sum(e&monitor)),ref=base,thresholds=thresholds.tolist(),cells=cells,arms={})
 for name,f in [
  ('empirical',lambda z:z['train'][0]>=20 and z['means'][0]>z['required']),
  ('pool_lb',lambda z:z['train'][0]>=20 and z['lower'][0]>z['required']),
  ('both_years_lb',lambda z:all(z['train'][j]>=20 and z['lower'][j]>z['required'] for j in (1,2)))]:
  states=[a for a,z in cells.items() if f(z)]
  selected=np.isin(code[J],states);k=J[selected];v=q.copy();v[k]^=True;score=ba(v[monitor],y[monitor])
  w=.5/np.bincount(classes[monitor],minlength=2)[classes]
  null=np.zeros(1024)
  for g in rows:
   mask=groups==g;a0=int(sum(mask&W[J]));b0=int(sum(mask&~W[J]));cnt=int(sum(mask&selected))
   if cnt:
    good=rng.hypergeometric(a0,b0,cnt,size=1024)
    q0=q[J[np.flatnonzero(mask)[0]]]
    plus=float(w[monitor&(y!=q0)][0]);minus=float(w[monitor&(y==q0)][0])
    null+=good*plus-(cnt-good)*minus
  out['arms'][name]=dict(states=states,ba=score,n=len(k),rep=int(sum(W[k])),harm=int(sum(~W[k])),random_median=base+float(np.median(null)),random_ge=float(np.mean(base+null+1e-14>=score)))
 return out
def ba(a,y):return float(sum(np.mean(a[y==v]==v) for v in (0,1))/2)
def arg(i,pin):
 f=Path(sys.argv[i]);assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
 return json.loads(f.read_bytes())
REG=arg(2,"872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e")
MAP=arg(3,"429317257f3be86c71fb95492bb82273b1572d8ff9285dee09d7f7ef9ada91c9")
print(json.dumps(run('D','unused')))
