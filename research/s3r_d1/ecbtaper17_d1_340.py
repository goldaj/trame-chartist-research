"""Reproduce the ECB 2017 guidance and net asset purchase announcement audit."""
import argparse
from datetime import datetime, timedelta
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re

DAYS="161208 170119 170309 170427 170608 170720 170907 171026 171214".split()

def run(folder):
    items={}
    seen=set()
    for key in DAYS:
        date=datetime.strptime(key,"%y%m%d").date()
        raw=(folder/f"{key}.html").read_bytes()
        assert len(raw) <= 184320
        plain=" ".join(unescape(re.sub(r"<[^>]*>"," ",raw.decode())).split())
        date_label=f"{date.day} {date:%B %Y}"
        if "Monetary policy decisions" not in plain or date_label not in plain:
            raise ValueError(f"Bad decision page {key}")
        rate=re.search(r"deposit facility will remain unchanged at ([\d.]+)%, ([\d.]+)% and ([-−][\d.]+)%",plain)
        if not rate:
            raise ValueError(f"No qualified triplet {key}")
        rates=[round(100*float(x.replace("−","-"))) for x in rate.groups()]
        pace=re.search(r"(?:current|new) monthly pace of €(\d+) billion",plain)
        forward={}
        for month,amount in [("April 2017",60),("January 2018",30)]:
            if re.search(rf"from {month}.{{0,150}}at a monthly pace of €{amount} billion",plain,re.I):
                forward[month]={"amount_billion":amount,"first_in_audit":month not in seen}
                seen.add(month)
        bias="present_or_lower" if "remain at present or lower levels" in plain else "present" if "remain at their present levels" in plain else None
        items[date.isoformat()]=dict(source=(folder/f"{key}.url").read_text().strip(),
            sha256=sha256(raw).hexdigest(), rates_mro_mlf_deposit_bp=rates, rates_guidance=bias,
            app_current_explicit_billion=int(pace[1]) if pace else None, forward=forward,
            first_simulated_origin=(date+timedelta(days=2)).isoformat()+"T00:00Z")
    return dict(cycle="D1-340",fit=False,protocol="28ada8910a7dbce3414435a323baa874ba886eb0",
        calendar="https://www.ecb.europa.eu/press/pr/date/2016/html/pr160914.en.html",
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),pages=items)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    print(json.dumps(run(p.parse_args().folder),indent=2,sort_keys=True))
