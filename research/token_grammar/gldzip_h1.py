"""One bounded sponsor request; no worksheet data decoded."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

URL="https://api.spdrgoldshares.com/api/v1/historical-archive?exchange=NYSE&lang=en&product=gld"
CAP=2*1024**2
XML=128*1024
PIECE=4096
PROTOCOL="6020fd0c99770953124a7a9a500c974a8de9905c"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kw):
        return None

def assess(status, headers, stream):
    r=dict(status=status, worksheet_values_read=0, bytes_read=0)
    if status not in (200,206) or headers.get("Content-Encoding","identity").lower()!="identity":
        return dict(r,verdict="no eligible transport")
    if status==206:
        m=re.fullmatch(r"bytes 0-(\d+)/(\d+)",headers.get("Content-Range",""))
        if not m or not 0<=int(m[1])<min(PIECE,int(m[2])):
            return dict(r,verdict="invalid range")
        body=stream.read(PIECE+1)
        r.update(bytes_read=len(body), total_advertised_bytes=int(m[2]))
        if len(body)!=int(m[1])+1 or not body.startswith(b"PK\x03\x04"):
            return dict(r,verdict="range length or signature not qualified")
        return dict(r,verdict="ZIP prefix only", prefix_sha256=hashlib.sha256(body).hexdigest())
    n=headers.get("Content-Length","")
    if n.isdecimal() and int(n)>CAP:
        return dict(r,verdict="declared body exceeds cap",total_advertised_bytes=int(n))
    body=stream.read(CAP+1)
    r["bytes_read"]=len(body)
    if len(body)>CAP:
        return dict(r,verdict="body exceeds cap")
    try:
        with zipfile.ZipFile(io.BytesIO(body)) as z:
            p=z.getinfo("xl/workbook.xml")
            if p.file_size>XML:
                return dict(r,verdict="metadata exceeds cap")
            with z.open(p) as f:
                xml=f.read(XML+1)
            if len(xml)>XML:
                return dict(r,verdict="metadata exceeds cap")
            names=[a.get("name") for a in ET.fromstring(xml).findall(".//{*}sheets/{*}sheet")]
            r.update(sheet_names=names,archive_sha256=hashlib.sha256(body).hexdigest())
    except (zipfile.BadZipFile, ET.ParseError, KeyError) as e:
        return dict(r,verdict="not a qualified workbook", error_type=type(e).__name__)
    return dict(r,verdict="workbook metadata only")

def run():
    req=urllib.request.Request(URL,headers={"Range":"bytes=0-4095","Accept-Encoding":"identity",
                                              "User-Agent":"TRAME-source-audit/1.0"})
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=16) as r:
            return assess(r.status,r.headers,r)
    except urllib.error.HTTPError as e:
        return assess(e.code,e.headers,None)
    except (TimeoutError,urllib.error.URLError) as e:
        return dict(error_type=type(e).__name__,bytes_read=0,verdict="transport error")

def check():
    assert assess(200,{"Content-Length":str(CAP+1)},None)["bytes_read"]==0
    assert assess(206,{"Content-Range":"bytes 0-4096/10000"},None)["bytes_read"]==0
    assert assess(200,{},io.BytesIO(b"x"*(CAP+2)))["bytes_read"]==CAP+1
    out=io.BytesIO()
    with zipfile.ZipFile(out,"w") as z:
        z.writestr("xl/workbook.xml", '<workbook><sheets><sheet name="Sample"/></sheets></workbook>')
        z.writestr("xl/worksheets/sheet1.xml", "unparseable")
    a=assess(200,{},io.BytesIO(out.getvalue()))
    assert a["sheet_names"]==["Sample"] and a["worksheet_values_read"]==0
    return 4

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--cache",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    a=p.parse_args()
    passed=check()
    if a.fetch and not a.cache.exists():
        a.cache.write_text(json.dumps(run()))
    print(json.dumps(dict(json.loads(a.cache.read_text()), fixtures_passed=passed,
                          protocol=PROTOCOL,btc_fit=False), indent=2, sort_keys=True))
