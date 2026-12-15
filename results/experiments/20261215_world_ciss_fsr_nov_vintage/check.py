from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import re,sys,json,hashlib
from lxml import etree

root,url = map(Path,sys.argv[1:3])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
pins=[sha(root),sha(url)]
assert pins==['288f46c71ff7eacbfd76ed2620115cd601cc20afbeb7658049c726c2c90334ab','cd1ef628d1e762a5e94c9892b0451b8ccfafb4e23c5f93f39200484d1dc5b4b6']
rx=re.compile(r'\bCISS\b|composite indicator of systemic stress|systemic stress',re.I)
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
def txt(elt):
    return ''.join(elt.xpath('.//m:t/text()',namespaces=ns))
def parse(z,n):return etree.fromstring(z.read(n))
All={};hits=[]
with ZipFile(root) as zs:
    for name in zs.namelist():
        with ZipFile(BytesIO(zs.read(name))) as z:
            wb=parse(z,'xl/workbook.xml')
            ss=[txt(n) for n in parse(z,'xl/sharedStrings.xml')] if 'xl/sharedStrings.xml' in z.namelist() else []
            inds={i for i,v in enumerate(ss) if rx.search(v)}
            rels={r.attrib['Id']:r.attrib['Target'] for r in parse(z,'xl/_rels/workbook.xml.rels')}
            sheets=wb.xpath('.//m:sheet',namespaces=ns)
            All[name]={'sheets':len(sheets),'matching_shared_strings':len(inds)}
            for sh in sheets:
                ref='xl/'+rels[sh.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')]
                if not ref.startswith('xl/worksheets/'):continue
                doc=parse(z,ref)
                for c in doc.xpath('.//m:c[@t="s" or @t="inlineStr" or @t="str"]',namespaces=ns):
                    kind=c.get('t');v=''.join(c.xpath('m:v/text()',namespaces=ns))
                    if kind=='s':
                        if int(v) not in inds:continue
                        v=ss[int(v)]
                    elif kind=='inlineStr':v=txt(c)
                    if rx.search(v):hits.append(dict(book=name,sheet=sh.get('name'),cell=c.get('r'),label=v[:160]))
print(json.dumps(dict(pins=pins,books=All,book_count=len(All),sheet_count=sum(x['sheets'] for x in All.values()),hits=hits),ensure_ascii=False,indent=2))
