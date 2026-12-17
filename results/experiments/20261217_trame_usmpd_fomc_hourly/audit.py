"""Conservative time gate and event-only pilot; never loads post-2021 BTC."""
from collections import Counter
import datetime as dt
import hashlib,json,math,sys
from pathlib import Path
from zoneinfo import ZoneInfo
import numpy as np
from openpyxl import load_workbook
from scipy.stats import binomtest
work=Path(sys.argv[1]); bank=Path(sys.argv[2])
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(work)=='5feac163a18b67d403b65007df31ee17d4e99c5d05d823f828908bb74b265bae'
assert digest(bank)=='a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01'
z=np.load(bank); dates=z['t']; y=z['y'].astype(bool); base=z['cut']>z['prior']
timestamp=lambda year:int(dt.datetime(year,1,1,tzinfo=dt.timezone.utc).timestamp())
assert min(dates)>=timestamp(2017) and max(dates)<timestamp(2022)
idx={int(t)-3600:j for j,t in enumerate(dates)}
mon=dates>=timestamp(2020)
N1=int((mon&y).sum());N0=int((mon&~y).sum())
w=load_workbook(work,read_only=True,data_only=True)
ans={}
events={}
for sheet in ['Statements','Minutes']:
 s=w[sheet].values; hdr=next(s)
 c=Counter(); selected=[]
 for row in s:
  date=row[0]
  if not isinstance(date,dt.datetime) or date.year<2017:continue
  if date.year>=2022:break
  a=dict(zip(hdr,row)); stamp=a['date_time']
  if sheet=='Statements' and a['Unscheduled']!=0:
   c['unscheduled_omitted']+=1;continue
  assert stamp.date()==date.date() and stamp.time()==dt.time(14,0),stamp
  ux=int(stamp.replace(tzinfo=ZoneInfo('America/New_York')).timestamp())
  switch_time=((ux+25*60+3599)//3600)*3600
  if switch_time not in idx:c['no_matched_origin']+=1;continue
  i=idx[switch_time]; assert ux+25*60<=int(dates[i])-3600<ux+85*60
  for k in ('UST2Y','SPFUT','TIPS10Y'):
   if isinstance(a[k],(int,float)) and math.isfinite(a[k]):c[k]+=1
  rate=a['UST2Y']; equity=a['SPFUT']
  eligible=all(isinstance(v,(int,float)) and math.isfinite(v) for v in [rate,equity])
  switch=bool(eligible and rate*equity<0)
  pred=bool(equity>0) if switch else bool(base[i])
  selected.append((date.year,i,switch,pred))
 assert len({i for _,i,_,_ in selected})==len(selected)
 def stats(items):
  _,ix,able,pred=zip(*items)
  ix=np.array(ix);able=np.array(able);pred=np.array(pred);truth=y[ix];before=base[ix]
  R=(pred==truth)&(before!=truth); H=(pred!=truth)&(before==truth)
  nR=int(R.sum()); nH=int(H.sum())
  return dict(n=len(items),aligned=int(able.sum()),up=int(truth.sum()),
              baseline_hits=int((before==truth).sum()),candidate_hits=int((pred==truth).sum()),
              flips=nR+nH,repairs=nR,harms=nH,
              sign_p=binomtest(nR,nR+nH).pvalue if nR+nH else None,
              realized_lift_pp_whole_monitor=50*((R&truth).sum()/N1+(R&~truth).sum()/N0-(H&truth).sum()/N1-(H&~truth).sum()/N0),
              oracle_repair_pp_whole_monitor=50*((R&truth).sum()/N1+(R&~truth).sum()/N0))
 d0=stats([x for x in selected if x[0]<2020]);d0.pop('realized_lift_pp_whole_monitor');d0.pop('oracle_repair_pp_whole_monitor')
 ans[sheet]=dict(coverage=dict(c),earlier=d0,monitor=stats([x for x in selected if x[0]>=2020]))
 events[sheet]=[i for _,i,_,_ in selected]
assert not (set(events['Statements'])&set(events['Minutes']))
print(json.dumps(ans,indent=2))
