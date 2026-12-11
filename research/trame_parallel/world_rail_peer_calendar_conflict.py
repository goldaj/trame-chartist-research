from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from io import BytesIO
from datetime import datetime
import json
from urllib.request import urlopen
import openpyxl
targets=[(s,d) for s in ("BNSF","NS","UP") for d in ("2019-12-25","2020-01-01")]
def run(p):
 s,d=p
 u=f'https://www.stb.gov/wp-content/uploads/files/rsir/{s}/{s.lower()}_data_{d}.xlsx'
 try:
  with urlopen(u,timeout=12) as f:b=f.read(2500000)
  w=openpyxl.load_workbook(BytesIO(b),read_only=True,data_only=True)
  data=[]
  for sh in w.worksheets:
   ds=[v.date().isoformat() for row in sh.iter_rows(min_row=1,max_row=15,min_col=1,max_col=20,values_only=True) for v in row if isinstance(v,datetime)]
   if ds:data.append((sh.title,list(dict.fromkeys(ds))[:4]))
  return dict(carrier=s,nominal=d,url=u,sha256=sha256(b).hexdigest(),modified=str(w.properties.modified),sheets=data)
 except Exception as e:return dict(carrier=s,nominal=d,url=u,error=str(e))
with ThreadPoolExecutor(max_workers=4) as e:
 print(json.dumps(list(e.map(run,targets)),sort_keys=True))
