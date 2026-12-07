"""Audit an exceptional release heading without modifying the frozen prior audit."""
import argparse,json,re
from datetime import datetime,timedelta
from hashlib import sha256
from pathlib import Path
from research.s3r_d1.fedsheetshock_d1_357 import extract,plain,CAP
PROTOCOL="b20685c4f26cf8533d9fb1d7f9066f724f5b3992"
DAYS=["20200312","20200319","20200326"]
SPE="20200319"

def digest(data):return sha256(data).hexdigest()

def verified_heading(b,pub):
    if not b or len(b)>CAP:raise ValueError("archive vide ou trop grande")
    head=plain(b.decode(errors="replace")[:32768])[:512]
    pattern=r"\bFEDERAL RESERVE statistical release For Release at (4:30 P\.M\.\s+E\s*D\s*T) "+re.escape(f"{pub:%B} {pub.day}, {pub:%Y}")+r"\b"
    if not re.search(pattern,head):raise ValueError("date d'exception non vérifiée")
    return "16:30 America/New_York (annoncée, non observée)"

def parse(b,pub,exceptional=False):
    if not exceptional:return (*extract(b,pub),None)
    hour=verified_heading(b,pub)
    # Normalize only the header token after verifying the original heading.
    prefix=f"Release Date: {pub:%A, %B} {pub.day}, {pub:%Y}\n".encode()
    return (*extract(prefix+b,pub),hour)

def run(folder,prior):
    prior_bytes=prior.read_bytes(); j=json.loads(prior_bytes)
    assert j["cycle"]=="D1-357" and not j["pages"][SPE]["passed"]
    pages={};parsed={};archive={}
    for d in DAYS:
        pub=datetime.strptime(d,"%Y%m%d")
        b=(folder/f"{d}.htm").read_bytes()
        assert digest(b)==j["pages"][d]["sha256"]
        archive[d]=b
        page=dict(sha256=digest(b),passed=False,source=j["pages"][d]["source"])
        try:
            wed,vals,labels,h=parse(b,pub,d==SPE)
            page.update(passed=True,wednesday=wed.date().isoformat(),labels=labels,header_time=h,
                        eligible_utc=(pub+timedelta(days=2)).date().isoformat())
            parsed[d]=(wed,vals)
        except ValueError as e:page["reason"]=str(e)
        pages[d]=page
    b=archive[SPE]
    for raw,d in ((b[:1024],SPE),(b,DAYS[0])):
        try:parse(raw,datetime.strptime(d,"%Y%m%d"),True)
        except ValueError:pass
        else:raise AssertionError("invalid test accepted")
    pairs={}
    for a,b in zip(DAYS,DAYS[1:]):
        if not (a in parsed and b in parsed):continue
        (ad,p),(bd,q)=parsed[a],parsed[b]
        assert (bd-ad).days==7
        res={k:q[k][0]-p[k][0]-q[k][1] for k in ("reserves","reverse_repo","tga")}
        pairs[f"{a}:{b}"]=dict(delta_residual_usd_millions=res,passes_rounding=max(map(abs,res.values()))<=1)
    return dict(cycle="D1-359",protocol=PROTOCOL,fit=False,prior_metrics_sha256=digest(prior_bytes),
                pages=pages,pairs=pairs,implementation_sha256=digest(Path(__file__).read_bytes()))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path);p.add_argument("prior",type=Path)
    a=p.parse_args();print(json.dumps(run(a.folder,a.prior),sort_keys=True,indent=2))
