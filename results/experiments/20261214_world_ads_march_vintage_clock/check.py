import hashlib,sys,zipfile,tempfile,shutil,re,json,math
from pathlib import Path
from datetime import datetime,date,timedelta
from collections import Counter
import openpyxl
from openpyxl.utils.cell import get_column_letter
from xml.etree import ElementTree as ET
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="6574c106662cd1287117252f10eb74d9ffaac2b35af02b3e726f46be5919c782"
lo,hi=date(2020,2,20),date(2020,4,18)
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
  if date(2020,3,1)<=d<=date(2020,4,15):cols[get_column_letter(j).encode()]=d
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
    for col,val in re.findall(rb'<c r="('+cols_rx+rb')'+raw+rb'"><v>([-+0-9.Ee]+)</v></c>',row):
     v=float(val);assert math.isfinite(v)
     values[cols[col]][date0]=v
D=sorted(values)
assert all(values[d] for d in D)
last={d:max(values[d]) for d in D}
changes=[]
for a,b in zip(D,D[1:]):
 assert last[a] in values[b]
 changes.append((values[a][last[a]],values[b][last[a]]))
print(json.dumps(dict(n=len(D),cells=sum(map(len,values.values())),last_date_offset=dict(Counter((last[d]-d).days for d in D)),signs=sum((a>0)!=(b>0) for a,b in changes),revision_max=max(abs(a-b) for a,b in changes),revision_over_001=sum(abs(a-b)>.01 for a,b in changes))))
