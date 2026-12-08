"""Audit twelve non-Thursday ALFRED candidate dates; not a forecast."""
from datetime import datetime,timezone,timedelta
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
import json
PROTOCOL="ae22e61b73fcb4dfd4a073ac9b5d56aec9cea449"
ALFRED="https://alfred.stlouisfed.org/release/downloaddates?ff=txt&rid=180"
DATA=[
 ("20170324","unresolved",""),
 ("20171122","index_only","https://www.dol.gov/newsroom/releases?page=370"),
 ("20171124","unresolved",""),
 ("20180918","unresolved",""),
 ("20181121","OPA","20181882"),
 ("20181123","unresolved",""),
 ("20190703","ETA",""),
 ("20191127","ETA",""),
 ("20201125","ETA",""),
 ("20201223","ETA",""),
 ("20211110","ETA",""),
 ("20211124","ETA",""),
]
NEAR={
 "20170324":("https://oui.doleta.gov/press/2017/032317.pdf#page=1","March 23 embargo; title marks corrected and seasonal revision"),
 "20180918":("https://oui.doleta.gov/press/2018/092018.pdf#page=1","September 20 embargo, regular release"),
}
def main():
    rows=[]
    for date,kind,alt in DATA:
        plain=datetime.strptime(date,"%Y%m%d")
        assert plain.weekday()!=3
        fmt=plain.strftime("%m%d%y")
        direct=f"https://oui.doleta.gov/press/{plain.year}/{fmt}.pdf#page=1"
        url=None;utc=None;h1=None;d1=None
        if kind in ("OPA","ETA"):
            url=direct if kind=="ETA" else f"https://www.dol.gov/sites/dolgov/files/OPA/newsreleases/ui-claims/{alt}.pdf#page=1"
            et=plain.replace(hour=8,minute=30,tzinfo=ZoneInfo("America/New_York"))
            t=et.astimezone(timezone.utc)
            utc=t.isoformat()
            h1=((t+timedelta(hours=1)).replace(minute=0)+timedelta(hours=1)).isoformat()
            d1=(t+timedelta(days=1)).replace(hour=0,minute=0).isoformat()
            assert plain.weekday()==2
        if kind=="index_only": url=alt
        rows.append(dict(date=date,classification=kind,verified_url=url,attempted_eta=direct,
            verified_embargo_utc=utc,candidate_H1=h1,candidate_D1=d1))
    print(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      manifest=ALFRED,rows=rows,neighbor_witnesses=NEAR,
      confirmed_primary=sum(x["verified_embargo_utc"] is not None for x in rows),
      index_only=sum(x["classification"]=="index_only" for x in rows),fit=False),sort_keys=True,indent=2))
if __name__=="__main__":
    main()
