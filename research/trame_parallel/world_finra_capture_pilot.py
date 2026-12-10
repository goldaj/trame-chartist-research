"""Metadata-only search for pre-2022 captures of FINRA margin statistics."""
import json,sys
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError
from urllib.parse import urlencode,urlparse
URL="https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-statistics"
DAYS=("20191231","20200331","20210413","20210718","20210815","20211231")
def run(cache):
    cache.mkdir(parents=True,exist_ok=True)
    out={}
    for t in DAYS:
        q="https://archive.org/wayback/available?"+urlencode({"url":URL,"timestamp":t})
        f=cache/(t+".json")
        if not f.exists():
            try:
                with urlopen(q,timeout=4) as r:b=r.read(80001)
                if len(b)>80000:raise ValueError("metadata exceeds bound")
                json.loads(b)
                f.write_bytes(b)
            except (URLError,ValueError,TimeoutError) as e:
                f.write_text(json.dumps({"error":type(e).__name__,"code":getattr(e,"code",None)}))
        b=f.read_bytes();x=json.loads(b);s=x.get("archived_snapshots",{}).get("closest",{});z=s.get("timestamp","")
        out[t]=dict(sha256=sha256(b).hexdigest(),capture=z if z and z<"2022" else None,
                    nominal_url=s.get("url") if z and z<"2022" else None,after_request=bool(z>t) if z else None,
                    status=s.get("status"),error=x.get("error"),http_code=x.get("code"))
    return out
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
