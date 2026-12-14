import hashlib,sys,zipfile,tempfile,shutil,re,json,math
from pathlib import Path
from datetime import datetime,date,timedelta
from collections import Counter
import openpyxl
from openpyxl.utils.cell import get_column_letter
from xml.etree import ElementTree as ET
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="6574c106662cd1287117252f10eb74d9ffaac2b35af02b3e726f46be5919c782"
lo,hi=date(2016,11,21),date(2021,12,31)
startrow=(lo-date(1960,3,1)).days+2
endrow=(hi-date(1960,3,1)).days+2
with zipfile.ZipFile(f) as z, tempfile.TemporaryFile() as x:
 q,=z.infolist();assert q.filename=="ADS_All_Vintages-zip.xlsx" and q.file_size<210*1024**2
 with z.open(q) as src:shutil.copyfileobj(src,x,1024*1024)
 x.seek(0)
 w=openpyxl.load_workbook(x,read_only=True,data_only=True,keep_links=False)
 cols={}
 for j,h in enumerate(next(w.active.iter_rows(max_row=1,values_only=True))[1:],2):
  d=datetime.strptime(h[-6:],"%m%d%y").date()
  if 2017<=d.year<=2021:cols[get_column_letter(j).encode()]=d
 w.close()
 x.seek(0)
 with zipfile.ZipFile(x) as zz:
  ss=zz.read('xl/sharedStrings.xml');assert len(ss)<2**20
  strs=[''.join(t.text or '' for t in s.iter() if t.tag.endswith('}t')) for s in ET.fromstring(ss)]
  cols_rx=b'|'.join(cols)
  values={d:{} for d in cols.values()}
  buffer=b''
  with zz.open('xl/worksheets/sheet1.xml') as sf:
   pat=b'<row r="'+str(startrow).encode()+b'"'
   while True:
    c=sf.read(2*1024**2);assert c
    buffer+=c; off=buffer.find(pat)
    if off>=0:
     buffer=buffer[off:];break
    buffer=buffer[-128:]
   for i in range(startrow,endrow+1):
    while b'</row>' not in buffer:
     c=sf.read(2*1024**2);assert c
     buffer+=c
    row,buffer=buffer.split(b'</row>',1)
    raw=str(i).encode()
    assert row.startswith(b'<row r="'+raw+b'"')
    j=re.search(rb'<c r="A'+raw+rb'" t="s"><v>([0-9]+)</v>',row)
    assert j
    date0=datetime.strptime(strs[int(j.group(1))],"%Y:%m:%d").date()
    assert date0==lo+timedelta(days=i-startrow)
    wanted=b'|'.join(c for c,d in cols.items() if -45<=(date0-d).days<=3)
    if not wanted:continue
    for col,val in re.findall(rb'<c r="('+wanted+rb')'+raw+rb'"><v>([-+0-9.Ee]+)</v></c>',row):
     v=float(val);assert math.isfinite(v)
     values[cols[col]][date0]=v

import csv
D=sorted(values);assert len(D)==439
C=Counter();L=Counter();Rev=Counter();J=[];annual={}
p=None
for d in D:
 a=annual.setdefault(d.year,Counter())
 vs=values[d]
 a["vintages"]+=1
 if any(k>d for k in vs):C["postdate_columns"]+=1
 vs={k:v for k,v in vs.items() if k<=d};assert vs
 l=max(vs);lev=vs[l];L[(d-l).days]+=1;a["max_age"]=max(a["max_age"],(d-l).days)
 z=vs.get(l-timedelta(days=7))
 dif=None if z is None else lev-z
 if dif is not None:C["level_change_available"]+=1
 rev=None
 if p:
  p0,old=p
  if p0 in vs:
   rev=vs[p0]-old;Rev["available"]+=1
   Rev["flip"]+=(old>0)!=(vs[p0]>0);Rev["largest_abs"]=max(Rev["largest_abs"],abs(rev))
 p=l,lev
 J.append((d,l,lev,dif,rev))
with open(sys.argv[2],'w',newline='') as fp:
 out=csv.writer(fp,lineterminator="\n");out.writerow(["vintage","latest_observation","level","delta_7","revision"]);out.writerows(J)
print(json.dumps(dict(n=len(D),cells=sum(map(len,values.values())),age=L,stats=C,revisions=Rev,annual=annual,sha256=hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest())))
