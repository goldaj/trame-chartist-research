import csv,sys,json,hashlib,re,html
from datetime import datetime,date,timedelta
from pathlib import Path
from decimal import Decimal
root=Path(sys.argv[1])
dates=['2021_06_30','2021_07_08','2021_09_01','2021_09_09']
def read(d):
 rel=date.fromisoformat(d.replace('_','-'))
 text=html.unescape(re.sub(r'<[^>]+>',' ',(root/f'{d}.html').read_text(errors='replace')))
 stamp=re.search(r'Release Date:\s*([A-Za-z]+\s+\d+,\s*2021)',text)
 assert stamp and datetime.strptime(stamp.group(1).replace('  ',' '),'%B %d, %Y').date()==rel
 f=root/f'{d}.csv';sha=hashlib.sha256(f.read_bytes()).hexdigest()
 raws=list(csv.reader(f.open(encoding='latin-1')))
 ix=next(i for i,v in enumerate(raws) if len(v)==15 and v[0]=='STUB_1' and re.search(r'^Fri \d',v[3]))
 head=raws[ix];p={}
 for asset in ('WTI - Cushing','Brent'):
  row=next(v for v in raws[ix+1:] if len(v)==len(head) and v[1].strip()==asset)
  vals={}
  for k,s in zip(head[5:],row[5:]):
   if re.fullmatch(r'-?\d+(?:\.\d+)?',s.strip()):
    q=datetime.strptime('2021 '+k.split()[-1],'%Y %m/%d').date()
    vals[q]=Decimal(s)
  assert len(vals)>=8 and max(vals)<rel
  p[asset]=vals
 return rel,p,sha
out={}
for i in (0,2):
 old,o,h0=read(dates[i]);now,p,h1=read(dates[i+1])
 na=now-timedelta(days=(now.weekday()-2)%7)
 data={}
 for k in o:
  common=o[k].keys()&p[k].keys();new=p[k].keys()-o[k].keys()
  data[k]={'common_prev':len(common),'changed_prev':sum(o[k][d]!=p[k][d] for d in common),
   'current_days':len(p[k]),'new_days':len(new),'newest_day':str(max(p[k])),
   'lags_days':sorted((now-d).days for d in new)}
 out[str(now)]={'anchor_before':str(old),'prior_csv_sha':h0,'current_csv_sha':h1,'fictitious_Wed':str(na),
   'hours_shifted':24*(now-na).days,'days_shifted':(now-na).days,
   'same_day_rates_count':len(p['WTI - Cushing'].keys()&p['Brent'].keys()),'assets':data}
print(json.dumps(out))
