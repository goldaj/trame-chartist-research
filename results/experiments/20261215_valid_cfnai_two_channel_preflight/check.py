import sys,re,hashlib,json,calendar
from pathlib import Path
from datetime import datetime,time,timezone
from zoneinfo import ZoneInfo
from decimal import Decimal
d=Path(sys.argv[1]); daypat=r'('+'|'.join(calendar.month_name[1:])+r')\s+\d{1,2},\s+20\d{2}'
num=r'[+\-−]?\d+\.\d{2}'
rows=[]
for i in range(1,13):
 f=d/f'{i:02}.txt'; p=d/f'{i:02}.pdf'; raw=f.read_text()
 head=raw.split('\n')[:9]; date=re.search(daypat,'\n'.join(head)).group()
 assert any('8:30 am Eastern Time' in v for v in head)
 t=datetime.strptime(date,'%B %d, %Y')
 assert t.year==2021 and t.month==i
 current=re.search(r'\bCurrent\s+('+num+r')\s+('+num+r')\s+',raw)
 previous=re.search(r'\bPrevious\s+N/A\s+('+num+r')\s+',raw)
 assert current and previous and current.start()<previous.start()
 x,b=[Decimal(v.replace('−','-')) for v in current.groups()]
 c=Decimal(previous.group(1).replace('−','-'))
 utc=t.replace(hour=8,minute=30,tzinfo=ZoneInfo('America/New_York')).astimezone(timezone.utc)
 rows.append((t.date().isoformat(),utc.strftime('%H:%M'),x,b,c,hashlib.sha256(p.read_bytes()).hexdigest()))
assert all(pr[2]==v[4] for pr,v in zip(rows,rows[1:]))

manifest={z['release']:z['pdf_sha256'] for z in json.loads(Path(sys.argv[2]).read_text())['releases']}
assert {d:sha for d,utc,x,b,c,sha in rows}==manifest
out=dict(releases=len(rows),nonzero_revisions=0,strict_oppositions=0,strict_same=0,
 flat_change=0,zero_compressed_total=0,opposition_zero_total=0,opposition_sign_lost=0,
 opposition_quarters={},opposition_revisions=[])
for d,utc,x,b,c,sha in rows:
 v=x-b;r=b-c;s0=x-c
 assert v+r==s0
 out['nonzero_revisions']+=int(r!=0)
 out['flat_change']+=int(v==0)
 out['zero_compressed_total']+=int(s0==0)
 out['strict_same']+=int(v*r>0)
 if v*r<0:
  q='Q'+str((int(d.split('-')[1])-1)//3+1)
  out['strict_oppositions']+=1
  out['opposition_quarters'][q]=out['opposition_quarters'].get(q,0)+1
  out['opposition_zero_total']+=int(s0==0)
  out['opposition_sign_lost']+=int(v*s0<=0)
  out['opposition_revisions'].append(dict(release=d,revision=str(r),abs_frac_vs_internal=float(abs(r/v))))
print(json.dumps(out,indent=2))
