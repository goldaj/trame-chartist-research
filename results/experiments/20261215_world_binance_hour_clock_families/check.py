from pathlib import Path
from zipfile import ZipFile
from collections import Counter
import csv,sys,json,datetime as dt
from hashlib import sha256
SYMBOLS=['ETHBTC','BTCUSDT','PAXGUSDT','USDCUSDT','ETHUSDT']
H=3600000
def ms(d):
 return int(dt.datetime.fromisoformat(d).replace(tzinfo=dt.timezone.utc).timestamp()*1000)
def stamp(t):
 return dt.datetime.fromtimestamp(t/1000,dt.timezone.utc).isoformat()
def feed(sym, folder):
 rows={}; duplicates=0; pins={}; missing=[]; off_grid=0
 for month in range(1,13):
  name=f'{sym}-1h-2021-{month:02d}.zip'
  p=Path(folder)/name
  if not p.exists():missing.append(month);continue
  expected=Path(str(p)+'.CHECKSUM').read_text().split()[0]
  assert sha256(p.read_bytes()).hexdigest()==expected; pins[name]=expected
  with ZipFile(p) as z:
   names=z.namelist();assert len(names)==1
   for r in csv.reader(z.read(names[0]).decode('utf-8-sig').splitlines()):
    t,c=int(r[0]),int(r[6]); assert ms('2021-01-01')<=t<ms('2022-01-01')
    if t%H:off_grid+=1;continue
    if t in rows:duplicates+=1;continue
    rows[t]=(c-t,float(r[5])>0)
 return rows,dict(duplicates=duplicates,off_grid=off_grid,missing_files=missing,pins=pins)
def main():
 by={};files={}
 for s,f in zip(SYMBOLS,sys.argv[1:]):
  by[s],files[s]=feed(s,f)
 assert len(by)==5
 summaries=[]
 for P in (SYMBOLS[:4],SYMBOLS):
  months=set(range(1,13))
  for s in P: months.difference_update(files[s]['missing_files'])
  classes=Counter(); per={s:Counter() for s in P}; forms=Counter(); events=[]
  grid=range(ms('2021-01-01'),ms('2022-01-01'),H)
  for t in grid:
   if dt.datetime.fromtimestamp(t/1000,dt.timezone.utc).month not in months: continue
   types={};an={}
   for s in P:
    x=by[s].get(t)
    state='missing' if x is None else ('irregular' if x[0]!=H-1 else ('active' if x[1] else 'zero'))
    types[s]=state;per[s][state]+=1
    if state=='irregular':an[s]=x[0]
   K=':'.join(str(sum(v==s for v in types.values())) for s in ('active','zero','irregular','missing'))
   classes[K]+=1
   if an:
    k='multi_exact' if len(an)>1 and len(set(an.values()))==1 else ('multi_divergent' if len(an)>1 else 'single')
    forms[k]+=1
    events.append(dict(open=stamp(t),nonstandard_offsets_ms=an,other={s:v for s,v in types.items() if s not in an}))
  summaries.append(dict(panel=P,months=sorted(months),group_counts_active_zero_irregular_missing=dict(classes),total_hours=sum(classes.values()),forms=dict(forms),per=per,events=events))
 print(json.dumps(dict(files=files,panels=summaries),indent=2))
if __name__=='__main__':main()
