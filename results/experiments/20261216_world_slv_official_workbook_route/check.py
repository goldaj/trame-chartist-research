from datetime import datetime,date
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import json,sys
from lxml import etree as E
p=Path(sys.argv[1]); pin="23655aae24fe45a5b84192798fdd9255e0774ff445c780f3ecdb81d0ab3b6577"
assert sha256(p.read_bytes()).hexdigest()==pin
parser=E.XMLParser(recover=True,resolve_entities=False,no_network=True)
x=E.parse(str(p),parser);s='urn:schemas-microsoft-com:office:spreadsheet'; ns={'s':s}
h=next(y for y in x.findall('s:Worksheet',ns) if y.get('{'+s+'}Name')=='Historical')
rows=h.findall('s:Table/s:Row',ns)
header=tuple(d.text for d in rows[0].findall('s:Cell/s:Data',ns))
assert header==('As Of','NAV per Share','Ex-Dividends','Shares Outstanding')
v={}
for row in rows[1:]:
 cells=row.findall('s:Cell/s:Data',ns)
 if len(cells)!=4:continue
 dt=datetime.strptime(cells[0].text,'%b %d, %Y').date()
 if dt>=date(2022,1,1):continue
 raw=cells[3].text
 if cells[3].get('{'+s+'}Type')!='Number':continue
 assert dt not in v
 v[dt]=int(Decimal(raw))
D=date.fromisoformat
edgar={'2020-12-31':600950000,'2021-01-29':647700000,'2021-03-31':619300000}
match={k:v.get(D(k))==value for k,value in edgar.items()}
q=sorted((d,n) for d,n in v.items() if D('2020-12-31')<=d<=D('2021-03-31'))
peak=max(q,key=lambda pair:pair[1])[0]
gross_lower=sum(abs(b[1]-a[1]) for a,b in zip(q,q[1:]))
out=dict(sha256=pin,sheets=[y.get('{'+s+'}Name') for y in x.findall('s:Worksheet',ns)],fields=header,pre2022_rows=len(v),from_date=str(min(v)),through_date=str(max(v)),edgar_matches=match,q1_peak_date=str(peak),q1_peak_above_start_pct=100*(v[peak]/v[D('2020-12-31')]-1),q1_net_changes=int(sum(a[1]!=b[1] for a,b in zip(q,q[1:]))),q1_daily_abs_net_over_gross_reported_pct=100*gross_lower/335050000,receipt_timestamps_present=False,xml_recovery_messages=len(parser.error_log))
print(json.dumps(out,indent=2))
