"""Crosswalk explicitly reported H.15 issues versus pinned Treasury snapshots."""
from datetime import date
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from research.token_grammar.bondnotch_d1_772 import KEYS

PROTOCOL="4b09fac930f4f3b97383c3a38f9eaa0b9d549309"
ANNOUNCEMENTS="https://www.federalreserve.gov/feeds/h15.html"
ORIGINALS=[
    ("2019-02-25","6MONTH","2.52","2.51"),
    ("2019-02-26","6MONTH","2.52","2.51"),
    ("2019-02-27","6MONTH","2.53","2.52"),
    ("2019-02-26","1YEAR","2.56","2.55"),
    ("2019-02-27","1YEAR","2.55","2.54")]
OMISSIONS=[("2018-09-17","2018-09-19"),("2020-08-19","2020-08-26")]
DELAY=(1,5,10,20,45)


def daygap(a,b):
    return (date.fromisoformat(b)-date.fromisoformat(a)).days


def window(a,b):
    n=daygap(a,b)
    return {str(k):n>k for k in DELAY}


def run(root):
    assert daygap("2019-02-25","2019-04-08")==42
    assert window("2019-02-25","2019-04-08")=={"1":True,"5":True,"10":True,"20":True,"45":False}
    assert not window("2018-09-17","2018-09-18")["1"]
    pins=json.loads(Path("research/s3r_d1/treasury_pins.json").read_text())
    rows={}
    for y,h in pins.items():
        raw=(root/f"yield-{y}.xml").read_bytes()
        assert sha256(raw).hexdigest()==h and b"<!DOCTYPE" not in raw
        for el in ET.fromstring(raw).findall(".//{*}properties"):
            r={x.tag.rsplit("}",1)[-1]:x.text for x in el}
            d=r["NEW_DATE"][:10]
            assert d.startswith(y) and d not in rows
            if d>"2021-12-03":continue
            rows[d]=r
    corrections=[];a="2019-04-08"
    for d,k,orig,revised in ORIGINALS:
        v=Decimal(rows[d]["BC_"+k]);o=Decimal(orig);n=Decimal(revised)
        corrections.append(dict(date=d,tenor=k,days_to_notice=daygap(d,a),cache_minus_original_bp=int(100*(v-o)),
                                cache_minus_revised_bp=int(100*(v-n)),date_precedes_notice=window(d,a)))
    missing=[dict(date=d,notice=a,days_to_notice=daygap(d,a),tenors_present=sum(bool(rows.get(d,{}).get("BC_"+k)) for k in KEYS),date_precedes_notice=window(d,a)) for d,a in OMISSIONS]
    early=[dict(date="2017-04-14",notice=a,days_to_notice=daygap("2017-04-14",a),treasury_date_exists="2017-04-14" in rows)
           for a in ("2017-04-25","2017-05-18")]
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      notices=ANNOUNCEMENTS,xml_sha256=pins,cells=corrections,omissions=missing,recurrence=early,
      pre_notice_by_delay={str(k):sum(e["date_precedes_notice"][str(k)] for e in corrections) for k in DELAY},
      market_rows_loaded=0,fit=False)


if __name__=="__main__":
    result=run(Path(sys.argv[1]))
    Path(sys.argv[2]).write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
