from datetime import datetime,timedelta
from collections import Counter
import openpyxl,sys,hashlib,json
from pathlib import Path
p=Path(sys.argv[1]);sha=hashlib.sha256(p.read_bytes()).hexdigest()
assert sha=='e05353caf126dd3c599ff66aa85d5fae2883ad2d40bfcfa6af3233adc694ec0e'
w=openpyxl.load_workbook(p,read_only=True,data_only=True)
assert "All datetimes are reported in GMT" in w['readme']['A2'].value
sh=w['surprises'];assert next(sh.values)[:2]==('Datetime','isMPC')
cut=datetime(2022,1,1);rows=[];cc=Counter();mat=Counter(); focus={}
expected={'2020-03-11','2020-03-19','2020-03-26','2020-08-06','2020-11-05'}
for d,is_mpc in sh.iter_rows(min_row=2,max_col=2,values_only=True):
 if d is None:continue
 assert isinstance(d,datetime) and isinstance(is_mpc,bool)
 if d>=cut:break
 rows.append((d,is_mpc))
 cc[f'{d.year}-{int(is_mpc)}']+=1
 day=d.date().isoformat()
 if day in expected:
  # Lower bound from publication plus the paper's measurement interval, not actual receipt.
  focus.setdefault(day,[]).append(dict(is_mpc=is_mpc, time=d.strftime('%H:%M'),mechanical=(d+timedelta(minutes=30 if is_mpc else 75)).strftime('%H:%M')))
for d,m in rows:mat[d.date()]|=1 if m else 2
assert len(set(rows))==len(rows)
print(json.dumps(dict(pre2022_rows=len(rows),multiplicity=dict(Counter(mat.values())),recent_counts={k:v for k,v in cc.items() if k[:4] in ['2017','2018','2019','2020','2021']},focus=focus)))
