import hashlib,sys,zipfile,tempfile,shutil,re,json
from pathlib import Path
from datetime import datetime
from collections import Counter
import openpyxl
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="6574c106662cd1287117252f10eb74d9ffaac2b35af02b3e726f46be5919c782"
with zipfile.ZipFile(f) as z, tempfile.TemporaryFile() as x:
 q,=z.infolist();assert q.filename=="ADS_All_Vintages-zip.xlsx" and q.file_size<210*1024**2
 with z.open(q) as src:shutil.copyfileobj(src,x,1024*1024)
 x.seek(0)
 w=openpyxl.load_workbook(x,read_only=True,data_only=True,keep_links=False)
 sh=w.active;r=next(sh.iter_rows(max_row=1,values_only=True))
 assert r[0]=='Date' and len(w.sheetnames)==1
 D=[]
 for h in r[1:]:
  m=re.fullmatch(r'ADS_INDEX_(\d{6})',h or '');assert m
  t=datetime.strptime(m.group(1),"%m%d%y").date()
  if 2017<=t.year<=2021:D.append(t)
 D=sorted(D);assert len(D)==len(set(D))
 print(json.dumps(dict(columns=len(r),by_year=dict(Counter(t.year for t in D)),by_weekday=dict(Counter(t.strftime('%a') for t in D)),gaps=dict(Counter((b-a).days for a,b in zip(D,D[1:]))),first=str(D[0]),last=str(D[-1]))))
