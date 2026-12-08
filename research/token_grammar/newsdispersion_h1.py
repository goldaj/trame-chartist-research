"""H1-580: bounded source qualification, never a market fit."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZipFile
from io import BytesIO
import json,subprocess
PROTOCOL="557c192e719b5ef4b79cf22cbcc8697ffc6bc286"
BASE="https://data.gdeltproject.org/gdeltv2/"
STAMPS=["2019070112"+m+"00" for m in ("00","15","30","45")]
CAP=8*1024*1024
def effective(counts):
    return sum(counts)**2/sum(n*n for n in counts) if counts else None
def admit(s):
    t=int(datetime.strptime(s,"%Y%m%d%H%M%S").replace(tzinfo=timezone.utc).timestamp())
    return datetime.fromtimestamp((t//3600+2)*3600,tz=timezone.utc).isoformat()
def scan(blob,s):
    data=Counter();seen={}
    with ZipFile(BytesIO(blob)) as z:
        names=z.infolist()
        if len(names)!=1 or names[0].filename!=s+".gkg.csv" or names[0].file_size>128*1024*1024: raise ValueError("zip schema/size")
        with z.open(names[0]) as f:
            for row in f:
                data["rows"]+=1
                a=row.rstrip(b"\r\n").split(b"\t",9)
                if len(a)<10 or not a[0].startswith(s.encode()+b"-"):
                    data["invalid_batch_or_schema"]+=1
                    continue
                if a[2]!=b"1":continue
                if not a[3] or not a[4].startswith((b"https://",b"http://")): 
                    data["invalid_web"]+=1
                    continue
                data["valid_web"]+=1
                v1=b"ECON_BITCOIN" in a[7].split(b";")
                v2=b"ECON_BITCOIN" in [x.split(b",",1)[0] for x in a[8].split(b";")]
                data["theme_v1"]+=v1;data["theme_v2"]+=v2
                data["theme_disagrees"]+=v1!=v2
                if v1:seen.setdefault(a[4],a[3].lower())
    d=Counter(seen.values())
    return dict(data,domains=len(d),unique_theme_urls=len(seen),effective_domains=effective(list(d.values()))),seen
def acquire(s):
    url=BASE+s+".gkg.csv.zip"
    p=subprocess.run(["curl","--silent","--show-error","--fail","--proto","=https","--max-time","10",
                      "--max-filesize",str(CAP),url],capture_output=True,check=False)
    m=dict(url=url,curl_returncode=p.returncode,bytes_received=len(p.stdout),guard_candidate_utc=admit(s))
    if p.returncode:
        return dict(m,reason=p.stderr.decode(errors="replace").strip().splitlines()[-1][:250]),{}
    if len(p.stdout)>CAP:raise ValueError("compressed cap")
    m["sha256"]=sha256(p.stdout).hexdigest()
    try:
        g,seen=scan(p.stdout,s)
        return dict(m,**g),seen
    except (ValueError,OSError) as exc:
        return dict(m,reason=str(exc)),{}
def run(out):
    assert effective([12])==1 and effective([2]*6)==6 and effective([]) is None
    assert admit("20190701110400").endswith("13:00:00+00:00")
    assert admit("20190701121500").endswith("14:00:00+00:00")
    with ThreadPoolExecutor(max_workers=4) as ex: result=list(ex.map(acquire,STAMPS))
    pooled={}
    for m,rows in result:
        for u,d in rows.items():pooled.setdefault(u,d)
    dom=Counter(pooled.values())
    good=sum("rows" in m and m.get("invalid_batch_or_schema",0)==0 and m.get("valid_web",0)>0 for m,_ in result)
    out.write_text(json.dumps(dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      batches=[m for m,_ in result],valid_batches=good,complete_hour=good==4,
      pooled_effective_domains=effective(list(dom.values())) if good==4 else None,
      publication_proven=False,trained=False),sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
