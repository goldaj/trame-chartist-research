from datetime import datetime
from pathlib import Path
from urllib.request import urlopen,Request
from urllib.error import URLError
from hashlib import sha256
from io import BytesIO
import json,re,sys,openpyxl,xlrd

ROUTES={
  "2021-10-13": "/documents/8440/lmcicharts-101321.xlsx",
  "2021-11-15": "/documents/8515/lmcicharts-111521.xlsx",
  "2021-12-09": "/documents/8543/lmcicharts-120921.xlsx"
}
def cell_rows(b):
    if b[:4]==b"PK\x03\x04":
        w=openpyxl.load_workbook(BytesIO(b),read_only=True,data_only=True)
        s=w.worksheets[0]
        head=None
        for r in s.values:
            tags=[v.strip().lower() if isinstance(v,str) else "" for v in r]
            if head is None and tags and tags[0]=="date":
                lev=[i for i,v in enumerate(tags) if v in ("level of activity","level of activity indicator")]
                mom=[i for i,v in enumerate(tags) if v in ("momentum","momentum indicator")]
                assert len(lev)==len(mom)==1, tags
                head=(0,lev[0],mom[0])
            elif head is not None:yield tuple(r[i] for i in head)
        assert head is not None
    else:
        assert b[:8]==bytes.fromhex("d0cf11e0a1b11ae1")
        w=xlrd.open_workbook(file_contents=b,on_demand=True);s=w.sheet_by_index(0)
        for i in range(s.nrows):
            r=s.row(i)
            if r[0].ctype==xlrd.XL_CELL_DATE:
                yield (xlrd.xldate_as_datetime(r[0].value,w.datemode),r[1].value,r[2].value)
def one(day,route,cache):
    path=cache/day
    if not path.exists():
        try:
            with urlopen(Request("https://www.kansascityfed.org"+route,headers={"Accept":"application/vnd.openxmlformats-officedocument.spreadsheetml.sheet, application/vnd.ms-excel;q=0.9"}),timeout=7) as f:
                b=f.read(4_000_001)
            assert len(b)<=4_000_000
            path.write_bytes(b)
        except (URLError,TimeoutError) as e:
            return dict(release=day,failed=type(e).__name__,http=getattr(e,"code",None))
    b=path.read_bytes()
    rows={}
    for t,x,y in cell_rows(b):
        if isinstance(t,str) and re.fullmatch(r'\d{4}:\d{2}',t):t=datetime.strptime(t,'%Y:%m')
        if not isinstance(t,datetime) or not all(isinstance(z,(int,float)) for z in (x,y)):continue
        k=t.strftime("%Y-%m")
        assert k not in rows
        rows[k]=(x,y)
    assert rows and max(rows)<=day[:7]
    top=max(rows)
    return dict(release=day,latest_observation=top,rows=len(rows),level=rows[top][0],momentum=rows[top][1],source=route,sha256=sha256(b).hexdigest())
if __name__=="__main__":
    cache=Path(sys.argv[1]);cache.mkdir(parents=True,exist_ok=True)
    print(json.dumps([one(k,v,cache) for k,v in ROUTES.items()],sort_keys=True,indent=2))















