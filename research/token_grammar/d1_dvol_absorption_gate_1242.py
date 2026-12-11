"""Frozen J+1 DVOL absorption gate, no direction fitting."""
import json
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
import numpy as np
from research.token_grammar import triscope as tr

DAY=86400
PIN="fe6adb6b30830d0e9e7c76676aefa00acb17857bd835f974e839ee459a8ca08e"
URL="https://www.deribit.com/api/v2/public/get_volatility_index_data"
PARAM=dict(currency="BTC",start_timestamp=1617235200000,end_timestamp=1640995199999,resolution="1D")
def source(cache):
 if not cache.exists():
  u=URL+"?"+urlencode(PARAM)
  with urlopen(u,timeout=12) as res:
   assert res.geturl()==u
   raw=res.read(900001)
  assert len(raw)<=900000
  cache.write_bytes(raw)
 j=json.loads(cache.read_bytes())["result"]
 rows=j["data"]
 assert j.get("continuation") is None and len(rows)==275
 assert sha256(json.dumps(rows,separators=(",",":")).encode()).hexdigest()==PIN
 assert [z[0] for z in rows]==list(range(PARAM["start_timestamp"],PARAM["end_timestamp"]+1,DAY*1000))
 return {r[0]//1000+DAY:r[4] for r in rows}

def ba(p,y):
 return float(.5*((p[y]).mean()+(~p[~y]).mean())) if y.any() and not y.all() else None

def diagnostics(t,y,base,masks,common):
 mo=t[common].astype("datetime64[s]").astype("datetime64[M]")
 months=np.unique(mo)
 ct=np.flatnonzero(common)
 choices=np.random.default_rng(20261211).integers(len(months),size=(2000,len(months)))
 ref=ba(base[common],y[common]);out={}
 for name,a in masks.items():
  b=base^(common&a)
  out[name]=dict(matched=ba(b[common],y[common]),full=ba(b,y),changed=int((b!=base).sum()),
       repaired=int(((b==y)&(base!=y)).sum()),new_errors=int(((b!=y)&(base==y)).sum()))
  blocks=[]
  for m in months:
   idx=ct[mo==m]
   blocks.append([sum(y[idx]),sum(~y[idx]),sum((b[idx].astype(int)-base[idx].astype(int))*y[idx]),sum((base[idx].astype(int)-b[idx].astype(int))*~y[idx])])
  sums=np.array(blocks)[choices].sum(axis=1)
  diff=.5*(sums[:,2]/np.maximum(sums[:,0],1)+sums[:,3]/np.maximum(sums[:,1],1))
  out[name].update(delta=out[name]["matched"]-ref,paired_month_ci95=np.quantile(diff,[.025,.975]).tolist(),block_n=len(months))
 return out

def run(cache):
 iv=source(cache)
 d,ref=tr.daily_record(Path("."),38)
 t, y, prior,p=[d[k] for k in ("t","y","prior","additive")]; y=y.astype(bool);base=p>prior
 assert len(t)==1826 and t.max()<tr.END
 f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
 h,closes,_=tr.read("H1",f); days,path=tr.daily(h,closes)
 px=dict(zip(days,path[:,-1]))
 assert all(y0==(px[z]>px[z-DAY]) for z,y0 in zip(t,y))
 o=t-DAY;ret=[];state=[];freq=[];delay=[];rv=[]
 def rms(x):return np.sqrt(np.mean(np.square(x)))
 for origin in o:
  last=origin-DAY
  if not all(last-k*DAY in iv for k in (0,1,7,8)) or not all(last-k*DAY in px for k in range(22)):
   ret.append(np.nan);state.append(False);freq.append(False);delay.append(False);rv.append(False);continue
  assert last+3600<=origin
  path=[px[last-k*DAY] for k in range(21,-1,-1)]
  r=np.diff(np.log(path)); ret.append(r[-1]);state.append(abs(r[-1])>=2*np.median(abs(r[:-1])) and r[-1]!=0)
  freq.append(iv[last]<=.95*iv[last-DAY]);delay.append(iv[last-7*DAY]<=.95*iv[last-8*DAY])
  rv.append(rms(r[-5:])<=.95*rms(r[-6:-1]))
 ret=np.array(ret);common=np.isfinite(ret);explicit=np.array(state)&(base==(ret>0))
 masks={"twin":np.zeros(len(t),dtype=bool),"dvol":explicit&freq,"spot_only":explicit,"dvol_lag7":explicit&delay,"realized_vol":explicit&rv}
 z=diagnostics(o,y,base,masks,common)
 return dict(eval=int(sum(common)),full=len(t),cut_ref=ref,input_sha256=tr.SOURCE,dvol_sha256=PIN,no_fit=True,results=z)
if __name__=="__main__":
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True,allow_nan=False))
