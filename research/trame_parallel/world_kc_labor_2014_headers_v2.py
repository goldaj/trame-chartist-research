from datetime import datetime
from io import BytesIO
from pathlib import Path
from openpyxl import load_workbook
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import re,json,sys,xlrd
PIN=[
  {
    "latest_observation": "2014-07",
    "level": -0.6047344207763672,
    "momentum": 1.220699667930603,
    "release": "2014-08-28",
    "rows": 271,
    "sha256": "90c2a6f5ab7e6e0b28ca4ddf1f7f47fc60b82bc9edcd76b117a75d303defc2bb",
    "source": "/documents/4409/lmcicharts-082814.xlsx"
  },
  {
    "latest_observation": "2014-08",
    "level": -0.523835301399231,
    "momentum": 1.1273853778839111,
    "release": "2014-09-10",
    "rows": 272,
    "sha256": "438989bada89295708cacaf38c4d72e3b8f62dc738e0a80bf15a4f573443d6ad",
    "source": "/documents/4407/lmcicharts-091014EAB144FE-64A0-4E27-B053-A846F0C4939C.xls"
  },
  {
    "latest_observation": "2014-09",
    "level": -0.5347779989242554,
    "momentum": 1.1190965175628662,
    "release": "2014-10-08",
    "rows": 273,
    "sha256": "9145af253ee4262d45e963a0be11a6cf1d14ba5179f64f98607e0becc677fd89",
    "source": "/documents/4405/lmcicharts-100814.xlsx"
  },
  {
    "latest_observation": "2014-10",
    "level": -0.4635208547115326,
    "momentum": 1.3052822351455688,
    "release": "2014-11-14",
    "rows": 274,
    "sha256": "370426355ab9c3a8c8fbb696f041c67dad3f70a27cf1a8796b9bd21094619b5b",
    "source": "/documents/4403/lmcicharts-111414.xlsx"
  },
  {
    "latest_observation": "2014-11",
    "level": -0.5027671456336975,
    "momentum": 1.3251429796218872,
    "release": "2014-12-10",
    "rows": 275,
    "sha256": "a30c7b623628d4f30dbc813572de5982223531aa7b4ccd8f486216c01ce04ffd",
    "source": "/documents/4401/lmcicharts-121014.xlsx"
  }
]
def tag(s):return re.sub(r"\s+"," ",s.strip().lower()) if isinstance(s,str) else ""
def read(cache,pin):
    date=pin["release"];path=cache/date
    if not path.exists():
        try:
            with urlopen("https://www.kansascityfed.org"+pin["source"],timeout=7) as f:
                b=f.read(4_000_001)
            assert len(b)<=4_000_000 and sha256(b).hexdigest()==pin["sha256"]
            path.write_bytes(b)
        except OSError as err:
            return dict(date=date,issue=type(err).__name__)
    b=path.read_bytes()
    assert sha256(b).hexdigest()==pin["sha256"]
    if b[:4]==b"PK\x03\x04":
        rows=list(load_workbook(BytesIO(b),read_only=True,data_only=True).worksheets[0].values)
    else:
        w=xlrd.open_workbook(file_contents=b);a=w.sheet_by_index(0);rows=[]
        for i in range(a.nrows):
            r=a.row(i);rows.append([xlrd.xldate_as_datetime(v.value,w.datemode) if v.ctype==xlrd.XL_CELL_DATE else v.value for v in r])
    headers=[]
    for row in rows[:30]:
        t=[tag(v) for v in row]
        lev=[i for i,v in enumerate(t) if v in ("activity","level of activity","level of activity indicator")]
        mom=[i for i,v in enumerate(t) if v in ("momentum","momentum indicator")]
        if len(lev)==len(mom)==1:headers.append((lev[0],mom[0]))
    if len(set(headers))!=1:return dict(date=date,issue="unresolved header",headers=headers)
    a,c=headers[0];top=""
    for r in rows:
        d=r[0]
        if isinstance(d,str) and re.fullmatch(r"\d{4}:\d{2}",d):d=datetime.strptime(d,"%Y:%m")
        if not isinstance(d,datetime) or not all(isinstance(r[i],(int,float)) for i in (a,c)):continue
        day=d.strftime("%Y-%m")
        if day>top:top=day;rr=r
    if not top:return dict(date=date,issue="no matching dates")
    return dict(date=date,latest=top,activity_column=a+1,momentum_column=c+1,activity=rr[a],momentum=rr[c],matches_previous=top==pin["latest_observation"] and rr[a]==pin["level"] and rr[c]==pin["momentum"])
if __name__=="__main__":
    cache=Path(sys.argv[1]);cache.mkdir(parents=True,exist_ok=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        out=list(pool.map(lambda p:read(cache,p),PIN))
    print(json.dumps(out,sort_keys=True,indent=2))
