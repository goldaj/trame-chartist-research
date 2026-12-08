"""Audit the Treasury XML time format in standard and daylight seasons."""
import json,re
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
P="486edb1f64a4313a1003775307ab22cc1e6b31dd"
BASE="https://www.treasurydirect.gov/"
S="xsd/Auction_v5_0_0.xsd"
N="{http://www.w3.org/2001/XMLSchema}"
DATES=("2021-01-12","2021-07-12")
def digest(a):return sha256(a).hexdigest()
def get(root,path,http):
    assert (root/http).read_text().split()==["200",BASE+path]
    raw=(root/Path(path).name).read_bytes()
    assert 0<len(raw)<=524288 and all(w not in raw for w in (b"<!DOCTYPE",b"<!ENTITY"))
    return ET.fromstring(raw),digest(raw)
def run(root):
    schema,hh=get(root,S,"schema.http")
    release=schema.find(".//"+N+"element[@name='ReleaseTime']")
    closing=schema.find(".//"+N+"element[@name='CompetitiveClosingTime']")
    typ=schema.find(".//"+N+"simpleType[@name='EmptyMilitaryTimeType']")
    fmt=schema.find(".//"+N+"simpleType[@name='MilitaryTimeType']")
    pattern=fmt.find(".//"+N+"pattern").get("value")
    texts=[i.text for item in (release,typ,fmt) for i in item.iter(N+"documentation") if i.text]
    legacy=Path("daily376/private/body.json").read_bytes()
    rows={r["auction_date"]:r for r in json.loads(legacy)["data"]}
    out={}
    for d in DATES:
        row=rows[d];name=row["xml_filenm_comp_results"]
        assert row["inflation_index_security"]=="No" and re.fullmatch(r"R_\d{8}_\d+.xml",name)
        xml,hs=get(root,"xml/"+name,Path(name).stem+".http")
        fields={i.tag.split("}")[-1]:i.text for i in xml.iter() if len(i)==0 and i.text}
        assert fields["AuctionDate"]==d and fields["CUSIP"]==row["cusip"]
        assert Decimal(fields["BidToCoverRatio"])==Decimal(row["bid_to_cover_ratio"])
        a,b=[fields[k] for k in ("CompetitiveClosingTime","ReleaseTime")]
        assert all(re.fullmatch(pattern,s) for s in (a,b))
        def minute(t):h,m=map(int,t.split(":"));return 60*h+m
        out[d]=dict(competitive_close=a,declared_release=b,within_file_difference_minutes=minute(b)-minute(a),
           sha256=hs,ratio_matches_api=True,explicit_zone_fields=[f for f in fields if re.search("zone|offset",f,re.I)])
    return dict(cycle="H1-461",protocol=P,qualified_utc_join=False,fit=False,events=out,
      schema=dict(url=BASE+S,sha256=hh,release_type=release.get("type"),closing_type=closing.get("type"),
                  optional_type_members=typ.find(N+"union").get("memberTypes"),required_time_pattern=pattern,
                  release_type_documentation=texts),legacy_sha256=digest(legacy),
      implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    print(json.dumps(run(Path("exotic461/private")),sort_keys=True,indent=2))
