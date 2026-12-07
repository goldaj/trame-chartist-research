"""Audit closed H.4.1 table rows in bounded Fed archived HTML retrievals."""
import argparse
from datetime import datetime,timedelta,timezone,date
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
from zoneinfo import ZoneInfo
DAYS="20210902 20210909 20210916 20210923 20210930".split()
PROTOCOL="774f4d82f1c216f90b8ba2e22c326f8ac1d37297"

def plain(x):return " ".join(unescape(re.sub(r"<[^>]+>"," ",x)).split())
def number(x):
    x=x.replace(",","").replace("−","-").replace(" ","")
    if not re.fullmatch(r"[+-]?\d+",x): raise ValueError(x)
    return int(x)

def audit(folder):
    pages={}; prev={}; first={}
    for d in DAYS:
        pub=datetime.strptime(d,"%Y%m%d")
        wed=pub-timedelta(days=1)
        raw=(folder/f"{d}.htm").read_bytes()
        assert len(raw)<=393216
        s=raw.decode(errors="replace")
        all_text=plain(s)
        named_date=f"{pub:%B} {pub.day}, {pub:%Y}"
        assert f"Release Date: Thursday, {named_date}" in all_text
        assert f"Wednesday {wed:%b} {wed.day}, {wed:%Y}" in all_text
        entries=dict()
        for row in re.finditer(r"<tr\b[^>]*>(.*?)</tr>",s,re.S|re.I):
            cells=[plain(x) for x in re.findall(r"<td\b[^>]*>(.*?)</td>",row[1],re.S|re.I)]
            if len(cells)!=5 or not cells[0]: continue
            label=cells[0]
            key=("tga" if label in ("Treasury, General Account","U.S. Treasury, General Account")
               else "reserves" if label=="Reserve balances with Federal Reserve Banks"
               else "aggregate_reverse_repo" if re.fullmatch(r"Reverse repurchase agreements( \d+)?",label)
               else "table5_assets" if label=="Total assets" else None)
            if not key or key in entries: continue
            assert "</table>" in s[row.end():].lower()
            values=[number(x) for x in (cells[2:] if key=="table5_assets" else cells[1:])]
            entries[key]=values
        assert set(entries)=={"tga","reserves","aggregate_reverse_repo","table5_assets"}
        time=bool(re.search(r"4:30 P\.M\. Eastern time",all_text,re.I))
        utc=pub.replace(hour=16,minute=30,tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc).isoformat() if time else None
        check={k:entries[k][0]-prev[k][0]-entries[k][1] for k in ("tga","reserves","aggregate_reverse_repo") if k in prev}
        if not first:first=entries
        pages[pub.date().isoformat()]=dict(source=f"https://www.federalreserve.gov/releases/h41/{d}/h41.htm",
            source_bytes=len(raw),source_prefix_only=b"</html>" not in raw.lower(),
            sha256=sha256(raw).hexdigest(),observation_wednesday=wed.date().isoformat(),
            published_header_utc=utc,next_utc_midnight_after_attested_hour=(pub.date()+timedelta(days=1)).isoformat()+"T00:00Z" if time else None,
            table1_average_minus_previous_minus_printed_delta_usd_millions=check,
            wed_relative_to_first={k:entries[k][0 if k=="table5_assets" else 3]/first[k][0 if k=="table5_assets" else 3]-1 for k in entries},
            aggregate_reverse_repo_is_not_overnight_only=True)
        prev=entries
    return dict(cycle="D1-346",fit=False,protocol=PROTOCOL,editions=pages,
                implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path)
    print(json.dumps(audit(p.parse_args().folder),indent=2,sort_keys=True))
