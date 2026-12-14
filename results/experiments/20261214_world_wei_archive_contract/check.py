import hashlib,sys,re
from pathlib import Path
from datetime import datetime
import openpyxl
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="9c664a2e78bed8b4b3541cb19e8a322b9122393aa7cf1bdfca4b8e60ca669ef6"
w=openpyxl.load_workbook(f,read_only=True,data_only=True,keep_links=False)
headers=next(w["2008-current"].iter_rows(max_row=1,values_only=True))
print(w.sheetnames)
D=[datetime.strptime(s.removeprefix('WEI as of '),'%m/%d/%Y').date() for s in headers if s and s.startswith('WEI as of ')]
print([str(d) for d in D if d.year<2022])
