"""Read the actual dated Z.1 L.216 tables before using a quarterly feature."""
import json,re,sys
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from datetime import datetime,time,timedelta
from zoneinfo import ZoneInfo
from html import unescape
DAYS=("20181206","20190920","20191212","20200611","20201210","20211209")
CODE="FL663067003"
NY=ZoneInfo("America/New_York")
def run(cache):
    cache.mkdir(parents=True,exist_ok=True)
    out={}
    for day in DAYS:
        assert day<"2022"
        u=f"https://www.federalreserve.gov/releases/z1/{day}/html/l216.htm"
        p=cache/(day+".html")
        if not p.exists():
            with urlopen(u,timeout=6) as r:b=r.read(1_000_001)
            assert len(b)<=1_000_000;p.write_bytes(b)
        raw=p.read_bytes()
        doc=raw.decode("utf-8-sig",errors="strict")
        matched=[];heads=[]
        for tr in re.findall(r"<tr\b[^>]*>(.*?)</tr>",doc,flags=re.I|re.S):
            cells=[" ".join(unescape(re.sub(r"<[^>]*>"," ",x)).split()) for x in re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>",tr,flags=re.I|re.S)]
            if CODE in cells:matched.append(cells)
            if "Series code" in cells and any(re.fullmatch(r"20\d\d Q[1-4]",a) for a in cells):heads.append(cells)
        assert matched and heads
        h=next(x for x in heads if len(x)==len(matched[0]));i=matched[0].index(CODE)
        assert i==h.index("Series code")
        rows=[{q:float(row[j].replace(",","")) for j,q in enumerate(h) if re.fullmatch(r"20\d\d Q[1-4]",q)} for row in matched]
        assert all(r==rows[0] for r in rows) and all("margin accounts at brokers and dealers" in " ".join(r).lower() for r in matched)
        dates=sorted(rows[0]);last,prev=dates[-1],dates[-2];values=rows[0]
        issue=datetime.strptime(day,"%Y%m%d").date()
        gate=datetime.combine(issue+timedelta(days=1),time(0),NY)
        out[day]=dict(source=u,sha256=sha256(raw).hexdigest(),display_rows=len(matched),scope=matched[0][i-1],
                      code=CODE,known_after_ny=gate.isoformat(),latest_title=last,previous_title=prev,
                      latest_bn=values[last],qoq_pp=100*(values[last]/values[prev]-1),
                      fixture_2019_q2=values.get("2019 Q2"))
    return out
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
