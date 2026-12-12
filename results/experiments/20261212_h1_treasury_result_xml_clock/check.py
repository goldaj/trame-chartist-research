from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from xml.etree import ElementTree as ET
import json,sys
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
def get(day, extension):
    filename=f"R_{day}_1.{extension}"
    url="https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/"+filename
    try:
        with urlopen(url,timeout=10) as f:
            raw=f.read(120001)
            meta={k:f.headers.get(k) for k in ("Content-Type","Last-Modified")}
        assert len(raw)<=120000
        if extension=="pdf":
            assert raw.startswith(b"%PDF-")
            output=out/filename;output.write_bytes(raw)
            import subprocess
            run=subprocess.run(["pdfinfo","-isodates",str(output)],capture_output=True,check=True,text=True,timeout=5)
            fields=[row for row in run.stdout.splitlines() if row.startswith(("CreationDate:","ModDate:","Pages:"))]
            return dict(day=day,sha=sha256(raw).hexdigest(),metadata=meta,fields=fields)
        # Treat these archival documents only as data.
        assert b"<!DOCTYPE" not in raw and b"<!ENTITY" not in raw
        tree=ET.fromstring(raw)
        (out/filename).write_bytes(raw)
        tags=[(x.tag.split("}")[-1],(x.text or "").strip()) for x in tree.iter()]
        selected=[(k,v) for k,v in tags if any(s in k.lower() for s in ("date","time","cusip","bidtocover","bid_to_cover"))]
        return dict(day=day,sha=sha256(raw).hexdigest(),metadata=meta,fields=selected)
    except URLError as e:
        return dict(day=day,error=type(e).__name__,status=getattr(e,"code",None))
with ThreadPoolExecutor(max_workers=2) as pool:
    print(json.dumps(list(pool.map(get,("20211213","20211220"),[sys.argv[2] if len(sys.argv)>2 else "xml"]*2))))
