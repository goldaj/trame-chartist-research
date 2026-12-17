import csv,gzip,hashlib,itertools,json,sys
from datetime import datetime
from pathlib import Path
import numpy as np
root=Path(sys.argv[1]).resolve(); sys.path.insert(0,str(root))
from research.s3r_d1 import censor_d1 as original
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_exotic.orbit import ridge
assert hashlib.sha256(Path(original.__file__).read_bytes()).hexdigest()=="f111bafe150a972bef4869b9f415446facaaffecb177bc037bf1903bac6a72d8"
pre=root/'H1.npz'
with np.load(pre,allow_pickle=False) as meta:
 count=int(meta['raw_rows']);last=int(meta['max_parsed_open'])
 assert count==87672 and last+3600==END
ts=[];cs=[];vs=[]
with gzip.open(root/'input/BTCUSD_bitstamp_hourly_2012-2026.csv.gz','rt',encoding='utf-8',newline='') as f:
 reader=csv.reader(f)
 assert next(reader)[:6]==['datetime_utc','open','high','low','close','volume']
 for row in itertools.islice(reader,count):
  t=int(datetime.fromisoformat(row[0]).timestamp())
  assert t<END and (not ts or t>ts[-1]) and t%3600==0 and row[0].endswith('+00:00')
  c=float(row[4]);v=float(row[5])
  assert np.isfinite(c) and np.isfinite(v) and c>0 and v>=0
  ts.append(t);cs.append(c);vs.append(v)
assert len(ts)==count and ts[-1]==last
ts=np.asarray(ts,dtype=np.int64);cs=np.asarray(cs);vs=np.asarray(vs)
t,paths=daily(ts,cs);vt,volume=daily(ts,vs);np.testing.assert_array_equal(t,vt)
ix=cohort(t);when=t[ix+1];y=paths[ix+1,-1]>paths[ix,-1]
assert (when<END).all()
inp=original.encode(t,paths,ix,volume)['additive']
origfile=root/'daily39/private_predictions.npz'
assert hashlib.sha256(origfile.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
ref=np.load(origfile,allow_pickle=False)
held=[];out={};early=[]
for year in range(2013,2022):
 a,b=[int(np.datetime64(str(v),'s').astype(int)) for v in (year,year+1)]
 fit=when<a-20*DAY;score=(when>=a)&(when<b)
 count=int(fit.sum());ns=int(score.sum());out[str(year)]={'train':count,'forecast':ns}
 if count<250 or not y[fit].any() or not (~y[fit]).any() or not ns:
  assert year<2017;out[str(year)]['validated']=False;continue
 assert when[fit].max()+20*DAY<when[score].min()
 prior=np.full(ns,float(y[fit].mean()));p=ridge(inp[fit],inp[score],y[fit])
 record=(when[score],p,prior)
 (early if year<2017 else held).append(record)
 out[str(year)]['validated']=True
t,p,pr=(np.concatenate(z) for z in zip(*held))
np.testing.assert_array_equal(t,ref['t'])
for p1,r in ((p,ref['additive']),(pr,ref['prior'])):np.testing.assert_allclose(p1,r,rtol=0,atol=1e-12)
np.testing.assert_array_equal(p>pr,ref['additive']>ref['prior'])
if early:
 te,pe,pre=(np.concatenate(z) for z in zip(*early))
 np.savez_compressed(root/'tips-reference-early-private.npz',t=te,probability=pe,prior=pre,y=y[np.searchsorted(when,te)])
out['overlap']=dict(n=len(t),max_prob=float(np.max(np.abs(p-ref['additive']))),max_prior=float(np.max(np.abs(pr-ref['prior']))),same_direction=True)
out['input_prefix']=dict(n=len(ts),end=int(ts[-1]),fingerprint=hashlib.sha256(ts.tobytes()+cs.tobytes()+vs.tobytes()).hexdigest())
print(json.dumps(out))
