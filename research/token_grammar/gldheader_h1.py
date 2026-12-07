"""Schema and notice qualification for sponsor GLD workbook."""
from argparse import ArgumentParser
import hashlib
import io
import json
from pathlib import Path
import posixpath
import re
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from research.token_grammar.gldzip_h1 import NoRedirect, URL, CAP

PROTOCOL="2cb83b5eb02a24e69708b1f9d5402c1788732b9a"
PART=8*1024**2
WORDS=re.compile(r'\b(date|close|closing|nav|spot|return|volume|price)\b',re.I)
NOTICE=re.compile(r'copyright|rights reserved|redistribut|license|proprietary|permission',re.I)

def part(z,name):
    x=z.getinfo(name)
    if x.file_size>PART:
        raise ValueError('part cap')
    return z.open(x)

def allxml(z,name):
    with part(z,name) as stream:
        return ET.parse(stream).getroot()

def literal(cell,strings):
    typ=cell.get('t')
    if typ=='s':
        idx=cell.findtext('{*}v')
        if idx is not None and idx.isdecimal():
            return strings[int(idx)]
    if typ=='inlineStr':
        return ' '.join(x.text or '' for x in cell.findall('.//{*}t'))
    if typ=='str':
        return cell.findtext('{*}v','')
    return ''

def window(z,name,strings,n):
    with part(z,name) as f:
        for _,e in ET.iterparse(f,events=('end',)):
            if e.tag.rsplit('}',1)[-1]!='row':
                continue
            if int(e.get('r','0'))>n:
                break
            for c in e.findall('{*}c'):
                s=' '.join(literal(c,strings).split())
                if s:
                    yield c.get('r',''),s
            e.clear()

def inspect(b):
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        book=allxml(z,'xl/workbook.xml')
        rel=allxml(z,'xl/_rels/workbook.xml.rels')
        mp={x.attrib["Id"]:x.attrib["Target"] for x in rel if x.get("TargetMode")!="External"}
        shp={}
        for sheet in book.findall(".//{*}sheets/{*}sheet"):
            rid=next(v for k,v in sheet.attrib.items() if k.endswith('}id'))
            target=mp[rid]
            dest=posixpath.normpath(target.lstrip('/') if target.startswith('/') else posixpath.join('xl',target))
            if not dest.startswith('xl/worksheets/'):
                raise ValueError('unexpected sheet path')
            shp[sheet.get('name')]=dest
        strings=[]
        if 'xl/sharedStrings.xml' in z.namelist():
            root=allxml(z,'xl/sharedStrings.xml')
            strings=[''.join(t.text or '' for t in s.findall('.//{*}t')) for s in root.findall('{*}si')]
        headers={}
        for c,s in window(z,shp['US GLD Historical Archive'],strings,15):
            if WORDS.search(s) and len(s)<=140 and not re.fullmatch(r'[-.\d,/$% ]+',s):
                headers[c]=s
        flags=0
        for _,s in window(z,shp['Disclaimer'],strings,20):
            flags+=bool(NOTICE.search(s))
        return dict(headers=headers,notice_pattern_matches=flags,market_values_converted=0,
                    archive_sha256=hashlib.sha256(b).hexdigest(),archive_bytes=len(b))

def check():
    e=ET.fromstring('<c t="n"><v>123.45</v></c>')
    assert literal(e,[])==''
    e=ET.fromstring('<c t="s"><v>0</v></c>')
    assert literal(e,['Closing Price'])=='Closing Price'
    e=ET.fromstring('<c t="inlineStr"><is><t>Trade Date</t></is></c>')
    assert WORDS.search(literal(e,[]))
    assert not WORDS.search('This is not a result')
    assert NOTICE.search('redistribution')
    return 5

def fetch():
    req=urllib.request.Request(URL,headers={'Accept-Encoding':'identity','User-Agent':'TRAME-source-audit/1.0'})
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=16) as r:
            if r.status!=200 or r.headers.get('Content-Encoding','identity').lower()!='identity':
                return dict(http_status=r.status,verdict='transport not qualified')
            b=r.read(CAP+1)
            if len(b)>CAP:
                return dict(http_status=r.status,verdict='archive exceeds cap')
            try:
                return dict(http_status=r.status,verdict='headers only',**inspect(b))
            except (ValueError, KeyError, IndexError, StopIteration, zipfile.BadZipFile, ET.ParseError) as e:
                return dict(http_status=r.status,verdict='schema not qualified',error_type=type(e).__name__)
    except urllib.error.HTTPError as e:
        return dict(http_status=e.code,verdict='HTTP error')
    except (TimeoutError,urllib.error.URLError) as e:
        return dict(error_type=type(e).__name__,verdict='transport error')

if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--fetch',action='store_true')
    a=p.parse_args()
    passed=check()
    if a.fetch and not a.cache.exists():
        a.cache.write_text(json.dumps(fetch()))
    print(json.dumps(dict(json.loads(a.cache.read_text()),fixture_assertions=passed,
                          protocol=PROTOCOL,btc_fit=False),sort_keys=True,indent=2))
