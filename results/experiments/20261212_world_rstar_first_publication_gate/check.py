import json,re
from datetime import datetime
from pathlib import Path
from hashlib import sha256
from openpyxl import load_workbook
p=Path("Holston_Laubach_Williams_real_time_estimates.xlsx")
raw=p.read_bytes()
assert len(raw)==1859579 and sha256(raw).hexdigest()=="803aaa140a4b4d15466508edb9363bcae1bf996b816a4d0aaf2d9437b85a1e0a"
w=load_workbook(p,read_only=True,data_only=True)
ed=[k for k in w.sheetnames if re.fullmatch(r"20[0-1][0-9]Q[1-4]|202[01]Q[1-4]",k)]
assert len(ed)==19 and (ed[0],ed[-1])==("2015Q4","2020Q2")
header=[]; dis=[]
for s in ed:
 hs=list(w[s].iter_rows(min_row=1,max_row=6,values_only=True))
 txt=" ".join(x for row in hs for x in row if isinstance(x,str)).lower()
 k=re.search(r"final data point\s*:\s*(\d{4}q[1-4])",txt)
 assert k and "one-sided" in txt
 ds=[a[0] for a in w[s].iter_rows(min_row=7,min_col=1,max_col=1,values_only=True) if isinstance(a[0],datetime) and a[0].year<=2021]
 d=max(ds);rowq=f"{d.year}Q{(d.month-1)//3+1}"
 if s!=k[1].upper() or s!=rowq:dis.append((s,k[1].upper(),rowq))
 header.append(("adjusted output gap" in txt,bool(re.search(r"release date|publication date|released on",txt))))
print(json.dumps(dict(pre2022_sheets=len(ed),first=ed[0],last=ed[-1],adjusted_gap=[k for k,(a,b) in zip(ed,header) if a],first_release_dates_in_headers=sum(b for a,b in header),mismatches=dis)))
