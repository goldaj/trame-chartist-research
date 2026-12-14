from html.parser import HTMLParser
from pathlib import Path
from datetime import datetime,date,timedelta
from statistics import median
import csv, subprocess, re,sys,hashlib,math,json,io
begin=date(1986,1,2);end=date(2021,12,31)
class Stop(Exception):pass
class T(HTMLParser):
 def __init__(self):super().__init__();self.field=None;self.buf=[];self.week=None;self.weekday_index=0;self.rows={}
 def handle_starttag(self,k,attrs):
  if k=='tr':self.week=None
  if k=='td':
   c=dict(attrs).get('class')
   self.field=c if c in ('B6','B3') else None;self.buf=[]
 def handle_data(self,s):
  if self.field:self.buf.append(s)
 def handle_endtag(self,k):
  if k!='td' or not self.field:return
  f=self.field;self.field=None
  if f=='B6':
   s=' '.join(''.join(self.buf).split())
   m=re.match(r'(\d{4}) ([A-Z][a-z]{2})-\s*(\d{1,2}) to ',s)
   if not m:return
   d=datetime.strptime(' '.join(m.groups()),'%Y %b %d').date()
   if d>end:raise Stop()
   self.week=d;assert d.weekday()==0,s
   self.weekday_index=0
  elif self.week is not None:
   d=self.week+timedelta(days=self.weekday_index);self.weekday_index+=1;assert self.weekday_index<=5
   if not begin<=d<=end:return
   assert d not in self.rows
   v=''.join(self.buf).strip().replace(',','')
   self.rows[d]=None if v in ('','-','NA','N/A','W','--') else float(v)
source='https://www.eia.gov/dnav/pet/hist/RWTCD.htm'
f=T();cut=False
with subprocess.Popen(['curl','-fsSL','--max-time','15',source],stdout=subprocess.PIPE,text=True,encoding='utf-8',errors='replace') as p:
 try:
  for line in p.stdout:f.feed(line)
 except Stop:
  cut=True;p.terminate()
 if not cut:assert p.wait()==0
dates=sorted(f.rows);assert len(dates)>9000 and dates[0]==begin and dates[-1]==end and cut
b=io.StringIO(); wr=csv.writer(b,lineterminator='\n');wr.writerow(['observed_date','WTI_CUSHING_SPOT'])
for d in dates:wr.writerow([d.isoformat(),'' if f.rows[d] is None else format(f.rows[d],'.2f')])
raw=b.getvalue().encode();Path(sys.argv[1]).write_bytes(raw)
sample=[(d,f.rows[d]) for d in dates if f.rows[d] is not None]
base=median(v for d,v in sample if d.year<2019 and v>0)
def sg(v):return (v>0)-(v<0)
pairs=list(zip(sample,sample[1:]));lp=0;pct=0;sym=0;anti=0;adj=0;weekend=0
for (a,x),(b,y) in pairs:
 lp+=int(x<=0 or y<=0)
 pct+=int(x!=0 and sg((y-x)/x)!=sg(y-x))
 sym+=int(abs(y)+abs(x)>0 and sg(2*(y-x)/(abs(y)+abs(x)))!=sg(y-x))
 anti+=int(sg(math.asinh(y/base)-math.asinh(x/base))!=sg(y-x))
 adj+=int((b-a).days==1);weekend+=int((b-a).days==3)
lost=sum(any(v<=0 for _,v in sample[i-11:i+1]) for i in range(11,len(sample)))
print(json.dumps(dict(first=dates[0].isoformat(),last=dates[-1].isoformat(),sha256=hashlib.sha256(raw).hexdigest(),
 calendar=(end-begin).days+1,source_rows=len(dates),blank=sum(v is None for v in f.rows.values()),observed=len(sample),
 nonpositive=sum(v<=0 for d,v in sample),negative=sum(v<0 for d,v in sample),zeros=sum(v==0 for d,v in sample),
 nonpositive_dates=[d.isoformat() for d,v in sample if v<=0],pairs=len(pairs),pairs_1_day=adj,pairs_3_days=weekend,
 invalid_log_pairs=lp,percentage_wrong_sign=pct,asinh_flips=anti,symmetric_flips=sym,invalid_windows12=lost,total_windows12=len(sample)-11)))
