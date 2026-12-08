"""Differentiate declared release time from auction closes and HTTP timestamps."""
import argparse,json,re,subprocess
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
P="a224f52d7c3a4a78c70fce82c2febffd10dd0832"
BASE="https://www.treasurydirect.gov/xml/"
DATES={"R_20211109_1":"2021-11-09","R_20211208_2":"2021-12-08"}

def fetch(root):
    root.mkdir(exist_ok=True,parents=True)
    def get(k):
        res=subprocess.run(["curl","-sSL","--max-filesize","524288","--max-time","12",
            "-D",str(root/(k+".headers")),"-o",str(root/(k+".xml")),
            "-w","%{http_code} %{url_effective}\n",BASE+k+".xml"],capture_output=True,check=True)
        (root/(k+".http")).write_bytes(res.stdout)
    with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(get,DATES))

def digest(x):return sha256(x).hexdigest()

def inspect(root):
    dataset=Path("daily374/metrics.json")
    a=json.loads(dataset.read_text())
    legacy=json.loads(Path("daily374/private/legacy.json").read_text())
    expected={r["auction_date"]:r["bid_to_cover_ratio"] for r in legacy["data"]}
    assert digest(Path("daily374/private/legacy.json").read_bytes())==a["requests"]["legacy"]["sha256"]
    assert all(r["bid_to_cover_matches_pdf"] for r in a["requests"]["legacy"]["matched_events"])
    out={}
    for k,d in DATES.items():
        doc=(root/(k+".xml")).read_bytes();headers=(root/(k+".headers")).read_text()
        assert 0<len(doc)<=524288 and b"<!DOCTYPE" not in doc and b"<!ENTITY" not in doc
        assert (root/(k+".http")).read_text().split()==["200",BASE+k+".xml"]
        assert re.search(r"^content-type:\s*(?:text|application)/xml\b",headers,re.M|re.I)
        xml=ET.fromstring(doc)
        fields={n.tag.split("}")[-1]:n.text for n in xml.iter() if len(n)==0 and n.text}
        assert fields["CUSIP"]=="91282CDJ7" and fields["AuctionDate"]==d
        assert Decimal(fields["BidToCoverRatio"])==Decimal(expected[d])
        times={name:val for name,val in fields.items() if "time" in name.lower()}
        assert all(re.fullmatch(r"\d{2}:\d{2}",times[k_]) for k_ in ("ReleaseTime","CompetitiveClosingTime"))
        def minute(t):a,b=map(int,t.split(":"));return 60*a+b
        modified=re.findall(r"^last-modified:\s*(.+)$",headers,re.M|re.I)
        out[d]=dict(url=BASE+k+".xml",sha256=digest(doc),date_fields={n:v for n,v in fields.items()
           if n in ("AuctionDate","AnnouncementDate","IssueDate","ReleaseDate")},
           schema=next((v for k_,v in xml.attrib.items() if k_.endswith("schemaLocation")),None),
           time_fields=times,release_minus_competitive_minutes_local=(
              minute(times["ReleaseTime"])-minute(times["CompetitiveClosingTime"])),
           explicit_clock_zone_fields={n:v for n,v in fields.items() if "zone" in n.lower() or "offset" in n.lower()},
           http_last_modified=modified[-1] if modified else None,
           ratio_matches_legacy_and_pdf=True)
    return dict(cycle="H1-459",protocol=P,qualified_utc_join=False,fit=False,events=out,
         legacy_qualification_sha256=digest(dataset.read_bytes()),
         implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    root=Path("exotic459/private")
    if a.fetch:fetch(root)
    print(json.dumps(inspect(root),sort_keys=True,indent=2))
