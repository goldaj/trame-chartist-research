import csv,sys,urllib.request
from datetime import datetime
from pathlib import Path
base='https://cdn-api.cboe.com/api/global/us_indices/daily_prices/'
start=datetime(2017,1,1); end=datetime(2022,1,1)
for n in ('VVIX','VIX'):
 req=urllib.request.Request(base+n+'_History.csv',headers={'User-Agent':'TRAME research public data qualification','Accept-Encoding':'identity'})
 rows=[]; previous=None
 with urllib.request.urlopen(req,timeout=10) as f:
  lines=(line.decode('utf-8-sig').strip() for line in f)
  reader=csv.reader(lines); header=[x.upper() for x in next(reader)]
  print(n,header, f.headers.get('Last-Modified'))
  for r in reader:
   if not r:continue
   d=datetime.strptime(r[0],'%m/%d/%Y')
   assert previous is None or d>previous
   previous=d
   if d>=end:break
   if d<start:continue
   i=header.index('CLOSE') if 'CLOSE' in header else header.index(n)
   assert float(r[i])>0
   rows.append((d.strftime('%Y-%m-%d'),r[i]))
 assert len(rows)>1180 and previous>=end
 with Path(n+'_2017_2021.csv').open('w') as f:
  csv.writer(f).writerows(rows)
