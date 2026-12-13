from pathlib import Path
from decimal import Decimal as D
import hashlib,json,sys,openpyxl
f=Path(sys.argv[1])
assert hashlib.sha256(f.read_bytes()).hexdigest()=="b660ca545a66e19acc64c7eb1c18524faab3a2f37c43a29b213399697b6b373f"
b=openpyxl.load_workbook(f,read_only=True,data_only=True)
def row(name):
    t=next(b[name].iter_rows(min_row=6,max_row=6,values_only=True))
    assert t[0]=="U.S."
    return D(str(t[2])),D(str(t[4]))
ap=row("Comparison April 30, 2018");may=row("Comparison May 7, 2018")
def change(a,b):return float((b/a-1)*100)
next_price=D("2.873") # EIA EMM_EPMR_PTE_NUS_DPG, observation 2018-05-14
print(json.dumps(dict(old_change=change(ap[0],may[0]),new_change=change(ap[1],may[1]),
 gap_0430=float(ap[1]-ap[0]),gap_0507=float(may[1]-may[0]),display_change=change(may[0],next_price),within_new=change(may[1],next_price)),indent=2))
