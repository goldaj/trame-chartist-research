from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from datetime import date
import json,re,sys,subprocess
pins={"2017-01-01":"de3efef2369906a2442e34ec43ea831e045fc4c10f19afef8a9a0e25acb92beb",
      "2020-01-01":"f74711326c516ee07d1c67b7872dbb6540c7d0b39a4250283ebd6499d7561ff1",
      "2021-01-01":"74236df49c32b89ab5ed668e0e1640e683a59732f4b63961f0d9766c737e177b"}
folder=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
data=[]
for k,h in pins.items():
    raw=(folder/(k+".json")).read_bytes();assert sha256(raw).hexdigest()==h
    data.extend(json.loads(raw)["data"])
subset=[]
for y in range(2017,2022):
    vals=sorted([r for r in data if r["auction_date"][:4]==str(y)],key=lambda r:r["auction_date"])
    subset.extend([vals[0],vals[-1]])
def get(r):
    day=r["auction_date"]; f=r["pdf_filenm_comp_results"]
    assert re.fullmatch("R_"+day.replace("-","")+r"_\d+\.pdf",f)
    url=f"https://www.treasurydirect.gov/instit/annceresult/press/preanre/{day[:4]}/{f}"
    try:
        target=out/f
        if target.is_file():
            raw=target.read_bytes()
        else:
            with urlopen(url,timeout=8) as response:
                raw=response.read(200001)
        assert len(raw)<=200000 and raw.startswith(b"%PDF-")
        h=sha256(raw).hexdigest()
        target=out/f;target.write_bytes(raw)
        s=subprocess.run(["pdftotext","-layout",str(target),"-"],capture_output=True,check=True,text=True,timeout=4).stdout
        d=date.fromisoformat(day)
        header=any(f"{d:%B} {dayfmt}, {d.year}" in "\n".join(s.splitlines()[:14]) for dayfmt in (str(d.day),f"{d.day:02d}"))
        code=bool(re.search(r"CUSIP\s+Number\s+"+re.escape(r["cusip"]),s))
        fields={}
        patterns={"comp":"Competitive","indirect_bidder":"Indirect Bidder","direct_bidder":"Direct Bidder","primary_dealer":"Primary Dealer"}
        for k,name in patterns.items():
            found=re.search(r"^\s*"+name+r"[^$\n]*\$([\d,]+)\s+\$([\d,]+)",s,re.M)
            fields[k]=bool(found) and [v.replace(",","") for v in found.groups()]==[r[k+"_tendered"],r[k+"_accepted"]]
        found=re.search(r"Bid.to.Cover Ratio:\s*\$[\d,]+/\$[\d,]+\s*=\s*(\d+\.\d+)",s)
        ratio=bool(found) and float(found[1])==float(r["bid_to_cover_ratio"])
        return dict(day=day,file=f,header=header,cusip=code,checks=fields,ratio=ratio,sha=h)
    except URLError as e:
        return dict(day=day,file=f,error=type(e).__name__,status=getattr(e,"code",None))
with ThreadPoolExecutor(max_workers=2) as pool:
    print(json.dumps(list(pool.map(get,subset)),sort_keys=True))
