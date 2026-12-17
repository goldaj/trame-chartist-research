import csv,datetime as dt,json,sys
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
f=Path(sys.argv[1]);r=Path(sys.argv[2])
D=86400
data=list(csv.DictReader((f/'candidates.csv').open()))
checks=list(csv.DictReader((f/'remaining_results.csv').open()))
assert len(data)==60 and len(checks)==29 and all(v['status']=='verified' for v in checks)
assert all(x['auction_date']<'2022' for x in data)
p=np.load(r/'daily39/private_predictions.npz'); e=np.load(r/'tips-reference-early-private.npz')
assert (p['t']<1640995200).all() and (e['t']<1640995200).all()
book={int(w):(bool(g),bool(c)) for xx,pp in ((p,'additive'),(e,'probability')) for w,g,c in zip(xx['t'],xx['y'],xx[pp]>xx['prior'])}
rows=[];hist=[]
for x in data:
 d=dt.date.fromisoformat(x['auction_date'])
 stamp=int(dt.datetime.combine(d+dt.timedelta(days=3),dt.time(0),dt.timezone.utc).timestamp())
 share=float(x['primary_dealer_accepted'])/float(x['comp_accepted'])
 feat=[float(x['high_yield']), np.nan, 100*(float(x['high_yield'])-float(x['avg_med_yield']))]
 if len(hist)>=6:
  h=np.asarray(hist[-6:]);feat[1]=float((np.sum(h<share)+.5*np.sum(h==share))/6)
 hist.append(share)
 if stamp in book and np.isfinite(feat).all():rows.append((d.year,stamp,feat,*book[stamp]))
yy=np.array([v[0] for v in rows]);stamp=np.array([v[1] for v in rows]);X=np.array([v[2] for v in rows]);Y=np.array([v[3] for v in rows],bool);B=np.array([v[4] for v in rows],bool)
train=yy<=2017;test=~train;y=Y[test];b=B[test];years=yy[test]
out=dict(train=int(train.sum()),test=int(test.sum()),test_up=int(y.sum()),test_down=int((~y).sum()))
if train.sum()<25 or test.sum()<18 or min(y.sum(),(~y).sum())<6:
 print(json.dumps(out|{'status':'coverage_below_protocol'}));sys.exit(0)
assert len(np.unique(years))==4
def ba(q,a):return float((q[a].mean()+(~q[~a]).mean())/2)
def run(cols):
 trainx=X[train][:,cols]; testx=X[test][:,cols]
 avg=trainx.mean(0);std=trainx.std(0);std[std==0]=1
 model=LogisticRegression(C=1.,penalty='l2',solver='lbfgs',class_weight='balanced',max_iter=1000)
 model.fit((trainx-avg)/std,Y[train])
 return model.predict_proba((testx-avg)/std)[:,1]>.5
cal=b.copy()
if Y[train].mean()!=.5:cal[:]=Y[train].mean()>.5
gen=np.random.default_rng(20261217);g=[np.flatnonzero(years==z) for z in np.unique(years)]
draws=[np.concatenate([g[i] for i in gen.integers(0,len(g),len(g))]) for _ in range(3000)]
all_t=p['t']; all_y=p['y'].astype(bool); all_b=p['additive']>p['prior']; sel=(all_t>=int(np.datetime64('2018-01-01','s').astype(int)))
idx=np.searchsorted(all_t,stamp[test]);np.testing.assert_array_equal(all_t[idx],stamp[test])
assert (sel[idx]).all() and np.array_equal(all_y[idx],y) and np.array_equal(all_b[idx],b)
def summarize(q):
 z=all_b.copy();z[idx]=q
 return dict(ba=ba(q,y),repairs=int(((q==y)&(b!=y)).sum()),harms=int(((q!=y)&(b==y)).sum()),full=ba(z[sel],all_y[sel]),annual={str(yr):(ba(q[years==yr],y[years==yr])-ba(b[years==yr],y[years==yr]) if 0<y[years==yr].sum()<(years==yr).sum() else None) for yr in np.unique(years)},ci=np.quantile([ba(q[j],y[j])-ba(b[j],y[j]) for j in draws if y[j].any() and (~y[j]).any()],[.025,.975]).tolist())
out.update(full_n=int(sel.sum()),base=summarize(b),cal=summarize(cal),primary=summarize(run([1,2])),stop=summarize(run([0])),dealer=summarize(run([1])),dispersion=summarize(run([2])),combined=summarize(run([0,1,2])))
out['confusion_tp_tn']={name:[int((q&y).sum()),int((~q&~y).sum())] for name,q in [('base',b),('calendar',cal),('primary',run([1,2])),('dealer',run([1]))]}; print(json.dumps(out))
