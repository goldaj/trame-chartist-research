"""Bounded serial FINRA retrieval for the fixed protocol. Data remain local."""
import argparse,csv,datetime as dt,hashlib,io,json,sys,time
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError,URLError

ap=argparse.ArgumentParser()
ap.add_argument('journal',type=Path);ap.add_argument('--batch',type=int,default=36)
a=ap.parse_args(); assert 1<=a.batch<=36
symbols={'SPY','QQQ','GLD'}; hdr=['Date','Symbol','ShortVolume','ShortExemptVolume','TotalVolume','Market']
done=set()
if a.journal.exists():
 for raw in a.journal.read_text().splitlines():
  r=json.loads(raw); assert r['date'] not in done;done.add(r['date'])
dates=[]
d=dt.date(2018,8,1)
while d<=dt.date(2021,12,28):
 if d.weekday() in (1,3):dates.append(d.strftime('%Y%m%d'))
 d+=dt.timedelta(days=1)
assert done<=set(dates)
todo=[d for d in dates if d not in done][:a.batch]
with a.journal.open('a') as f:
 for day in todo:
  rec={'date':day}
  url=f'https://cdn.finra.org/equity/regsho/daily/CNMSshvol{day}.txt'
  try:
   with urlopen(url,timeout=12) as res: raw=res.read(2_000_001)
  except HTTPError as e:
   if e.code!=404:
    print('STOP',day,e.code,file=sys.stderr);break
   rec['status']='unavailable_404'
  except (URLError,TimeoutError) as e:
   print('STOP',day,type(e).__name__,file=sys.stderr);break
  else:
   if len(raw)>2_000_000: raise ValueError('oversize file')
   d0=csv.reader(io.StringIO(raw.decode('utf-8-sig')),delimiter='|')
   assert next(d0)==hdr,day
   out={}
   for row in d0:
    if len(row)!=6 or row[1] not in symbols:continue
    stamp,key,short,exempt,total,scope=row
    assert stamp==day and key not in out
    short,exempt,total=map(int,(short,exempt,total))
    assert 0<=exempt<=short<=total and total>0
    out[key]=dict(short=short,exempt=exempt,total=total,market=scope)
   rec['sha256']=hashlib.sha256(raw).hexdigest()
   scopes={v['market'] for v in out.values()}
   if set(out)==symbols and len(scopes)==1:
    rec.update(status='complete',rows=out)
   else:rec.update(status='missing_or_mismatched_symbols',symbols=sorted(out),scopes=sorted(scopes))
  f.write(json.dumps(rec,sort_keys=True)+'\n');f.flush()
  done.add(day);print(day,rec['status'],flush=True)
  time.sleep(2.1)
print(f'coverage {len(done)} of {len(dates)}')
