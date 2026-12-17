import csv,datetime as dt,hashlib,json,sys
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
f=Path(sys.argv[1]);r=Path(sys.argv[2])
raw=(f/'fiscal-raw.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='ecfe9878ffe2b276c0f83947e3f8f8a849b35a2f1fa6a3d74e292b193a1aa776'
data=json.loads(raw)['data']; assert all('2012'<=v['auction_date']<'2022' for v in data)
pfile=r/'daily39/private_predictions.npz';assert hashlib.sha256(pfile.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
p=np.load(pfile);e=np.load(r/'tips-reference-early-private.npz')
assert (p['t']<1640995200).all() and (e['t']<1640995200).all()
book={int(w):(bool(g),bool(c)) for xx,pp in ((p,'additive'),(e,'probability')) for w,g,c in zip(xx['t'],xx['y'],xx[pp]>xx['prior'])}
confirmed={v['date'] for v in csv.DictReader((f/'results.csv').open()) if v['status']=='verified'}
a=[v for v in data if v['original_security_term']=='10-Year']; b=[v for v in data if v['original_security_term']=='5-Year']
orig_dates={v['auction_date'] for v in a}
def timestamp(d):
 return int(dt.datetime.combine(d+dt.timedelta(days=3),dt.time(0),dt.timezone.utc).timestamp())
def bank(xs,monitor):
 hist=[];out=[];skips={}
 for v in xs:
  d=dt.date.fromisoformat(v['auction_date']); z=timestamp(d)
  share=float(v['primary_dealer_accepted'])/float(v['comp_accepted'])
  h=np.asarray([s for s,_ in hist[-6:]])
  rank=float((np.sum(h<share)+.5*np.sum(h==share))/6)
  if (d.year>=2018)==monitor:
   why=None
   if monitor and v['auction_date'] in orig_dates:why='original_overlap'
   elif len(h)<6:why='fewer_than_six_prior'
   elif z not in book:why='missing_baseline'
   elif monitor and (v['auction_date'] not in confirmed or any(a not in confirmed for _,a in hist[-6:])):why='missing_PDF'
   if why:skips[why]=skips.get(why,0)+1
   else:out.append((d.year,z,rank,*book[z]))
  hist.append((share,v['auction_date']))
 return out,skips
train,_=bank(a,False);test,missing=bank(b,True);assert len(train)==30
y=np.array([v[3] for v in test],bool);base=np.array([v[4] for v in test],bool)
result=dict(train=len(train),test=len(test),up=int(y.sum()),down=int((~y).sum()),missing=missing,pdfs=len(confirmed))
if len(test)<12 or min(y.sum(),(~y).sum())<4:
 print(json.dumps(result|{'status':'coverage_below_protocol'}));sys.exit(0)
ft=np.array([v[2] for v in train])[:,None];yt=np.array([v[3] for v in train],bool)
fv=np.array([v[2] for v in test])[:,None];my=ft.mean(0);sd=ft.std(0);sd[sd==0]=1
m=LogisticRegression(C=1.,penalty='l2',solver='lbfgs',class_weight='balanced',max_iter=1000)
m.fit((ft-my)/sd,yt);q=m.predict_proba((fv-my)/sd)[:,1]>.5
cal=base.copy()
if yt.mean()!=.5:cal[:]=yt.mean()>.5
all_t=p['t']; all_y=p['y'].astype(bool); all_b=p['additive']>p['prior'];mask=(all_t>=int(np.datetime64('2018-01-01','s').astype(int)))
dest=np.array([v[1] for v in test]);ix=np.searchsorted(all_t,dest);np.testing.assert_array_equal(all_t[ix],dest)
years=np.array([v[0] for v in test]);g=[np.flatnonzero(years==z) for z in np.unique(years)];gen=np.random.default_rng(20261217)
draws=[np.concatenate([g[i] for i in gen.integers(0,len(g),len(g))]) for _ in range(3000)]
def ba(a,b):return float((a[b].mean()+(~a[~b]).mean())/2)
def out(a):
 k=all_b.copy(); k[ix]=a
 return dict(ba=ba(a,y),full=ba(k[mask],all_y[mask]),repairs=int(((a==y)&(base!=y)).sum()),harms=int(((a!=y)&(base==y)).sum()),annual={str(yr):(ba(a[years==yr],y[years==yr])-ba(base[years==yr],y[years==yr]) if 0<y[years==yr].sum()<(years==yr).sum() else None) for yr in np.unique(years)},ci=np.quantile([ba(a[i],y[i])-ba(base[i],y[i]) for i in draws if y[i].any() and (~y[i]).any()],[.025,.975]).tolist(),tp=int((a&y).sum()),tn=int((~a&~y).sum()))
print(json.dumps(result|dict(full_n=int(mask.sum()),ref=out(base),calendar=out(cal),transfer=out(q))))
