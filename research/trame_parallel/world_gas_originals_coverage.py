"""Inspect continuity of the EIA originals workbook, no market data."""
from datetime import date,timedelta
from hashlib import sha256
from pathlib import Path
from collections import Counter
import json,sys,re
import xlrd
b=Path(sys.argv[1]).read_bytes()
w=xlrd.open_workbook(file_contents=b,on_demand=True);s=w.sheet_by_name("original_data")
by={}
for i in range(2,s.nrows):
    serial=s.cell_value(i,0)
    if not isinstance(serial,(float,int)):continue
    t=xlrd.xldate_as_datetime(serial,w.datemode).date()
    if not date(2013,1,1)<=t<date(2022,1,1):continue
    note=str(s.cell_value(i,10)).strip()
    by.setdefault(t,[]).append({"stock_number":isinstance(s.cell_value(i,9),(float,int)),"note":bool(note),"clock_text":bool(re.search(r'\b(?:a\.m\.|p\.m\.|ET|EST|EDT)\b|\d+:\d+',note))})
out={}
for i in range(2013,2022):
    day=date(i,1,1); end=date(i+1,1,1); expected=[]
    while day<end:
        if day.weekday()==4:expected.append(day)
        day+=timedelta(days=1)
    z=[(d,r) for d,v in by.items() if d.year==i for r in v]
    out[i]={"expected_fridays":len(expected),"friday_records":sum(d in by for d in expected),"duplicate_dates":sum(len(v)>1 for d,v in by.items() if d.year==i),
            "records":len(z),"records_with_note":sum(r["note"] for d,r in z),"clock_text":sum(r["clock_text"] for d,r in z),"valid_stock_numbers":sum(r["stock_number"] for d,r in z),"first":min((d.isoformat() for d,r in z),default=None),"last":max((d.isoformat() for d,r in z),default=None)}
print(json.dumps({"sha256":sha256(b).hexdigest(),"by_year":out},sort_keys=True,indent=2))
