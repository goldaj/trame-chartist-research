"""Audit whether Treasury securities from two tenors have the same release minute."""
import argparse,json,re,subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree as ET
P="d9c92ffc81d5fa848e4e713b5c682dc1483e8589"
BASE="https://www.treasurydirect.gov/xml/"
TENORS=("2-Year","7-Year")
YEARS=("2017","2019","2021")
def digest(a):return sha256(a).hexdigest()
def population():
    raw=Path("daily379/private/body.json").read_bytes()
    rows=json.loads(raw)["data"];pairs=defaultdict(dict)
    for r in rows:
        term=r["original_security_term"]
        if term in TENORS:pairs[r["auction_date"]][term]=r
    joint={d:rr for d,rr in sorted(pairs.items()) if set(rr)==set(TENORS)}
    sample={d:joint[d] for yr in YEARS for d in [next(d for d in joint if d.startswith(yr))]}
    return sample,len(joint),digest(raw)
def fetch(root,sample):
    root.mkdir(exist_ok=True,parents=True)
    names=[r["xml_filenm_comp_results"] for rr in sample.values() for r in rr.values()]
    assert len(set(names))==6 and all(re.fullmatch(r"R_\d{8}_\d+\.xml",n) for n in names)
    def get(n):
        proc=subprocess.run(["curl","-sSL","--max-filesize","524288","--max-time","12",
            "-o",str(root/n),"-w","%{http_code} %{content_type} %{url_effective}\n",BASE+n],
            capture_output=True,check=False)
        (root/(n+".curl")).write_text(str(proc.returncode)+"\n")
        (root/(n+".http")).write_bytes(proc.stdout)
    with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(get,names))
def minute(s):
    if not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]",s):return None
    h,m=map(int,s.split(":"));return 60*h+m
def inspect(root,sample,n,source):
    out={}
    for d,rr in sample.items():
        fields={};mins={}
        for term,r in rr.items():
            n_=r["xml_filenm_comp_results"]
            row=dict(url=BASE+n_)
            fields[term]=row
            hp=root/(n_+".http");bp=root/n_;cp=root/(n_+".curl")
            if cp.exists():row["curl_exit"]=int(cp.read_text())
            if not (hp.exists() and bp.exists()) or len(hp.read_text().split())<2:
                row["status"]="no_complete_capture"
                continue
            status,*ct,url=hp.read_text().split()
            raw=bp.read_bytes()
            row.update(sha256=digest(raw),http=int(status))
            if status!="200" or url!=BASE+n_ or not ct or ct[0] not in ("text/xml","application/xml"):continue
            assert 0<len(raw)<=524288 and all(w not in raw for w in (b"<!DOCTYPE",b"<!ENTITY"))
            xml=ET.fromstring(raw);f={i.tag.split("}")[-1]:i.text for i in xml.iter() if len(i)==0 and i.text}
            assert f["AuctionDate"]==d and f["CUSIP"]==r["cusip"]
            assert Decimal(f["BidToCoverRatio"])==Decimal(r["bid_to_cover_ratio"])
            a,b=f.get("ReleaseTime",""),f.get("CompetitiveClosingTime","")
            mins[term]=minute(a)
            row.update(ratio_matches=True,declared_release=a,competitive_close=b,
                       explicit_zone_fields=[f_ for f_ in f if re.search("zone|offset",f_,re.I)])
        diff=(mins[TENORS[1]]-mins[TENORS[0]] if all(mins.get(t) is not None for t in TENORS) else None)
        out[d]=dict(tenors=fields,seven_minus_two_minutes_local=diff)
    return dict(cycle="H1-464",protocol=P,qualified_utc_join=False,fit=False,events=out,
      calendar_common_days=n,api_inventory_sha256=source,implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fetch",action="store_true");a=p.parse_args()
    root=Path("exotic464/private")
    sample,n,h=population()
    if a.fetch:fetch(root,sample)
    print(json.dumps(inspect(root,sample,n,h),sort_keys=True,indent=2))
