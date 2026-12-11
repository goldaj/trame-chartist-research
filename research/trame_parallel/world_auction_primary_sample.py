"""WORLD: sample dates from Treasury primary results without guessing publication hour."""
from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError
from hashlib import sha256
import json,re,sys,subprocess
import xml.etree.ElementTree as ET
BASE="https://www.treasurydirect.gov/instit/annceresult/press/preanre/"
API=Path("experiments-local/world_auction_ladder_2015_16/sources/body.json")
def fetch(path,url):
    if path.exists():return path.read_bytes()
    try:
        with urlopen(url,timeout=5) as f:raw=f.read(750000)
    except URLError as e:return None
    path.write_bytes(raw)
    return raw
def run(folder):
    folder.mkdir(parents=True,exist_ok=True)
    raw=API.read_bytes();assert sha256(raw).hexdigest()=="e8961b94a0275c57badef698bac423fee0b4292e5e0b0bd35e8999e89b072d7a"
    data=sorted(json.loads(raw)["data"],key=lambda x:x["auction_date"]);out=[]
    for tenor,reopen in (("2-Year","No"),("7-Year","No"),("10-Year","Yes")):
        x=next(z for z in data if z["original_security_term"]==tenor and z["reopening"]==reopen)
        d=x["auction_date"];fn=x["xml_filenm_comp_results"]
        assert re.fullmatch(r"R_\d{8}_\d+\.xml",fn) and fn[2:10]==d.replace("-","")
        base=BASE+d[:4]+"/";raw=fetch(folder/fn,base+fn)
        c=x["cusip"];v=float(x["bid_to_cover_ratio"])
        result=dict(tenor=tenor,reopening=reopen,date=d,cusip=c,api_ratio=v,xml_url=base+fn,xml_parsed=False,pdf_verified=False)
        if raw and not raw.startswith(b"%PDF"):
            try:
                doc=ET.fromstring(raw);result["xml_parsed"]=True;result["xml_sha256"]=sha256(raw).hexdigest()
                fields={z.tag.split("}")[-1]:z.text for z in doc.iter()}
                result["xml_fields"]=sorted(k for k in fields if any(j in k.lower() for j in ("ratio","cover","date","time","cusip")))
                result["clock_claimed"]=False
            except ET.ParseError:pass
        pdf=fn.replace(".xml",".pdf");raw=fetch(folder/pdf,base+pdf)
        if raw and raw.startswith(b"%PDF"):
            t=subprocess.check_output(["pdftotext","-layout",str(folder/pdf),"-"],timeout=3,text=True)
            line=next((k for k in t.splitlines() if "Bid-to-Cover Ratio" in k),"")
            m=re.search(r"=\s*(\d+\.\d+)",line)
            result["pdf_ratio"]=float(m.group(1)) if m else None
            result["pdf_verified"]=bool(c in t and m and float(m.group(1))==v)
            result["pdf_sha256"]=sha256(raw).hexdigest()
        result["pdf_url"]=base+pdf;out.append(result)
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":run(Path(sys.argv[1]))
