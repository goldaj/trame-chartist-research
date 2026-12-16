from pathlib import Path
import sys,hashlib
import openpyxl
p=Path(sys.argv[1])
print("sha256="+hashlib.sha256(p.read_bytes()).hexdigest())
b=openpyxl.load_workbook(p,data_only=True,read_only=True)
for w in b:
 for j,r in enumerate(w.iter_rows(values_only=True),start=1):
  if any(str(i).strip() in {"SI","SIL","SIT"} or "5000 SILVER" in str(i) for i in r):
   print(w.title,j,[i for i in r if i is not None])
