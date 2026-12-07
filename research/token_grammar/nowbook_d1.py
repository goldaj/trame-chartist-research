"""One capped GDPNow workbook metadata audit."""
import argparse
from hashlib import sha256
import io
import json
from pathlib import Path
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from research.token_grammar.gldzip_h1 import NoRedirect

PROTOCOL="9a9ed862f7708c954c07725ba19cf412183c97a8"
URL=("https://www.frbatlanta.org/-/media/Documents/cqer/researchcq/gdpnow/"
     "GDPTrackingModelDataAndForecasts.xlsx?hash=747962CAAD5279CA91D71980DC92F5BC&la=en")
CAP=4*1024**2
XML=256*1024

def inspect(b):
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        info=z.getinfo("xl/workbook.xml")
        if info.file_size>XML: raise ValueError("metadata cap")
        with z.open(info) as s: x=s.read(XML+1)
        if len(x)>XML: raise ValueError("metadata cap")
        e=ET.fromstring(x)
        names={r.get("name") for r in e.findall(".//{*}sheets/{*}sheet")}
        return dict(sheet_count=len(names), expected_sheets={k:k in names for k in
                    ("TrackingArchives","TrackingDeepArchives","TrackRecord")}, worksheet_values_read=0)

def assess(headers,s):
    if headers.get("Content-Encoding","identity").lower()!="identity":
        return dict(verdict="wrong encoding",bytes_read=0)
    n=headers.get("Content-Length","")
    if n.isdecimal() and int(n)>CAP:
        return dict(verdict="declared body exceeds cap",bytes_read=0,advertised_bytes=int(n))
    b=s.read(CAP+1)
    if len(b)>CAP:return dict(verdict="body exceeds cap",bytes_read=len(b))
    try:
        return dict(verdict="metadata only",bytes_read=len(b),sha256=sha256(b).hexdigest(),
                    **inspect(b))
    except (ValueError, KeyError, zipfile.BadZipFile, ET.ParseError) as e:
        return dict(verdict="workbook metadata not qualified",bytes_read=len(b),error_type=type(e).__name__)

def check():
    assert assess({"Content-Length":str(CAP+1)},None)["bytes_read"]==0
    z=io.BytesIO()
    with zipfile.ZipFile(z,"w") as w:
        w.writestr("xl/workbook.xml","<workbook><sheets><sheet name='TrackingArchives'/></sheets></workbook>")
        w.writestr("xl/worksheets/sheet1.xml","invalid if opened")
    x=assess({},io.BytesIO(z.getvalue()))
    assert x["expected_sheets"]["TrackingArchives"] and x["worksheet_values_read"]==0
    assert assess({},io.BytesIO(b"html"))["verdict"]=="workbook metadata not qualified"
    return 3

def run():
    req=urllib.request.Request(URL,headers={"Accept-Encoding":"identity","User-Agent":"TRAME-source-audit/1.0"})
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=16) as r:
            if r.status!=200: return dict(http_status=r.status,verdict="transport not qualified",bytes_read=0)
            return dict(http_status=r.status,**assess(r.headers,r))
    except urllib.error.HTTPError as e:
        return dict(http_status=e.code,verdict="transport not qualified",bytes_read=0,
                    location=e.headers.get("Location"))
    except (TimeoutError,urllib.error.URLError) as e:
        return dict(error_type=type(e).__name__,bytes_read=0,verdict="transport error")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--cache",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    passed=check()
    if a.fetch and not a.cache.exists():a.cache.write_text(json.dumps(run()))
    print(json.dumps(dict(json.loads(a.cache.read_text()),fixture_assertions=passed,
                          protocol=PROTOCOL,btc_fit=False),sort_keys=True,indent=2))
