"""Diagnostic-only sensitivity to nearby close conventions."""
import hashlib,json,sys
from pathlib import Path
import numpy as np,pandas as pd
root,hbank,dbank=map(Path,sys.argv[1:4])
at=lambda yr:int(np.datetime64(f'{yr}-01-01','s').astype(int))
assert hashlib.sha256(hbank.read_bytes()).hexdigest()=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
d=np.load(dbank);h=hashlib.sha256()
for k in d.files:h.update(k.encode());h.update(d[k].tobytes())
assert h.hexdigest()=='9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0'
s=[]
for yr in (2019,2020,2021):
 a=pd.read_csv(root/'input'/f'BTCUSD_bitstamp_1min_{yr}.csv.gz',usecols=['datetime_utc','close'])
 ts=pd.to_datetime(a.pop('datetime_utc'),utc=True).astype('int64').to_numpy()//10**9
 assert np.all(np.diff(ts)>0) and np.all(ts%60==0) and at(yr)<=ts[0]<=ts[-1]<at(yr+1)
 assert np.isfinite(a.close).all() and (a.close>0).all()
 s.append(pd.Series(a.close.to_numpy(),index=ts))
cl=pd.concat(s)
def run(z,key,P):
 t=z['t']; y=z['y'].astype(bool); base=z[key]>z['prior']
 assert t.min()>=at(2017) and t.max()<at(2022)
 sel=t>=at(2020); t=t[sel]; y=y[sel]; base=base[sel]
 adjust=np.arange(1,16)*60
 def v(b):return cl.reindex((b[:,None]-adjust).ravel()).to_numpy().reshape(-1,15)
 left,right=v(t-P),v(t)
 good=np.isfinite(left).all(1)&np.isfinite(right).all(1)
 left,right,y,base,t=left[good],right[good],y[good],base[good],t[good]
 assert np.array_equal(right[:,0]>left[:,0],y)
 r=1e4*np.abs(np.log(right[:,0]/left[:,0]))
 miss=base!=y
 rows={}
 for alternative in (2,3,5,15):
  a,b=((left[:,1],right[:,1]) if alternative==2 else
      (np.median(left[:,:alternative],1),np.median(right[:,:alternative],1)))
  disag=(b>a)!=y
  def out(z):return dict(n=int(z.sum()),changed=int((z&disag).sum()))
  rows['previous_minute' if alternative==2 else 'median_'+str(alternative)]=dict(
    all=out(np.ones(len(t),bool)),errors=out(miss),correct=out(~miss),
    abs_ret_bins=[out(r<5),out((r>=5)&(r<20)),out(r>=20)],
    years=[out(t<at(2021)),out(t>=at(2021))])
 return dict(total=int(sel.sum()),common=int(good.sum()),ties=int((right[:,0]==left[:,0]).sum()),rows=rows)
print(json.dumps(dict(H1=run(np.load(hbank),'cut',3600),J1=run(d,'additive',86400)),indent=2))
