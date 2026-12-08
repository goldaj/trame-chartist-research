"""Audit NY Fed Primary Dealer API documentation, without consuming estimates."""
import argparse,json,re
from hashlib import sha256
from pathlib import Path
PROTOCOL="f8265655026e834e6924bddc94ed0c15e363ac56"
API="https://markets.newyorkfed.org/static/docs/"
PAGE="https://www.newyorkfed.org/markets/counterparties/primary-dealers-statistics"

def digest(data):return sha256(data).hexdigest()

def extract(html,spec):
    assert re.search(r"url:\s*['\"]\./markets-api\.yml['\"]",html)
    paths=re.findall(r"^\s{1}/api/pd/[^:\n]+(?=:)",spec,re.M)
    sections=re.split(r"^  (?=pd-[a-z-]+:)",spec,flags=re.M)
    wanted=("pd-asof-dates-record","pd-seriesbreak-record","pd-timeseries-record","pd-timeseries-set-record")
    fields={}
    examples={}
    for section in sections:
        if ":" not in section:continue
        name=section.split(":",1)[0].strip()
        if name not in wanted:continue
        fields[name]=re.findall(r"^    (\w+):",section,re.M)
        examples[name]=re.findall(r"^     example: ['\"]((?:PD|SBN)[A-Z0-9-]+)['\"]\s*$",section,re.M)
    assert set(fields)==set(wanted) and "/api/pd/get/asof/{date}.{format}" in map(str.strip,paths)
    for k in ("pd-asof-dates-record","pd-timeseries-set-record"):
        assert not any(re.search(r"publ|revis|mill[eé]|vintage|releas|first",c,re.I) for c in fields[k])
    return dict(paths=[x.strip() for x in paths],records=fields,code_examples=examples)

def run(folder):
    transfer={"api.html":API+"markets-api.html","dealers.html":PAGE,"markets-api.yml":API+"markets-api.yml"}
    raw={k:(folder/k).read_bytes() for k in transfer}
    assert max(map(len,raw.values()))<=524288
    a,b,c=(raw[k].decode("utf-8") for k in transfer)
    out=extract(a,c)
    assert re.search(r"Thursdays at approximately 4:15 p\.m\..{0,80}previous week's statistics",b,re.S)
    assert re.search(r"January 28, 1998 to present",b)
    o=dict(cycle="H1-450",protocol=PROTOCOL,fit=False,feeds_fetched=0,
           cadence_indicative="Thursday 16:15, previous week's statistics",
           coverage_description_start="1998-01-28",first_publication_verified=False,
           asof_means_observation_key=True,docs=out,
           source={k:dict(url=v,bytes=len(raw[k]),sha256=digest(raw[k])) for k,v in transfer.items()},
           implementation_sha256=digest(Path(__file__).read_bytes()))
    return o

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path)
    print(json.dumps(run(p.parse_args().folder),indent=2,sort_keys=True))
