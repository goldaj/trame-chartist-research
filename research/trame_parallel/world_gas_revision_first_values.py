"""Read the EIA originals workbook. Only the pinned dates are exported."""
from urllib.request import urlopen,Request
from datetime import datetime
from zoneinfo import ZoneInfo
from hashlib import sha256
import json
import xlrd
u="https://ir.eia.gov/ngs/revisions.xls"
with urlopen(Request(u,headers={"Accept":"application/vnd.ms-excel, application/octet-stream;q=0.9"}),timeout=10) as f:
    b=f.read(2_000_001)
assert len(b)<=2_000_000 and b[:8]==bytes.fromhex("d0cf11e0a1b11ae1")
w=xlrd.open_workbook(file_contents=b,on_demand=True);s=w.sheet_by_name("original_data")
revised=dict(zip(("2018-07-13","2018-07-20","2018-07-27","2018-08-03","2018-08-10","2018-08-17","2018-08-24","2018-08-31","2021-03-19"),[2248,2272,2305,2353,2386,2435,2504,2567,1750]))
rows={};notes={}
for i in range(2,s.nrows):
    serial=s.cell_value(i,0)
    if not isinstance(serial,(float,int)): continue
    dd=xlrd.xldate_as_datetime(serial,w.datemode).date().isoformat()
    if dd not in revised:continue
    val=int(s.cell_value(i,9));rows[dd]={"original":val,"current":revised[dd],"difference":revised[dd]-val}
    notes[dd]=" ".join(str(s.cell_value(i,10)).split())
assert len(rows)==len(revised)
assert "September 10, 2018, at 3:00 p.m." in notes["2018-08-31"]
assert "1,746 Bcf to 1,750 Bcf" in notes["2021-03-19"]
t=datetime(2018,9,10,15,tzinfo=ZoneInfo("America/New_York"))
print(json.dumps({"sha256":sha256(b).hexdigest(),"announced_2018_utc":t.astimezone(ZoneInfo("UTC")).isoformat(),"rows":rows},sort_keys=True,indent=2))
