from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import tempfile,subprocess,re,json,sys,xml.etree.ElementTree as ET
BASE='https://www.treasurydirect.gov/instit/annceresult/press/preanre/2021/'
NAMES=('R_20210310_2','R_20210512_2','R_20211109_1')
def fetch(name,ext,dr):
 p=dr/(name+'.'+ext);h=p.with_suffix('.'+ext+'.txt')
 r=subprocess.run(['curl','-sSL','--max-time','8','--max-filesize','2000000','-D',str(h),'-o',str(p),'-w','%{http_code}',(BASE if ext=='pdf' else 'https://www.treasurydirect.gov/xml/')+p.name],capture_output=True,text=True,timeout=10)
 ret=dict(url=(BASE if ext=='pdf' else 'https://www.treasurydirect.gov/xml/')+p.name,status=r.stdout.strip(),curl_exit=r.returncode)
 if h.exists():
  raw=h.read_text(errors='replace');headers=dict((k.lower(),v.strip()) for k,v in re.findall(r'^([\w-]+):\s*(.*?)\r?$',raw,re.M))
  ret.update(last_modified=headers.get('last-modified'),content_type=headers.get('content-type'))
 if r.returncode or not p.exists() or ret['status']!='200':return ret
 data=p.read_bytes();ret.update(bytes=len(data),sha256=sha256(data).hexdigest())
 if ext=='pdf' and data.startswith(b'%PDF'):
  u=subprocess.run(['pdfinfo','-rawdates',str(p)],capture_output=True,text=True,timeout=3)
  ret['metadata']={k:v for k,v in re.findall(r'^([A-Za-z]+):\s*(.+)$',u.stdout,re.M) if k in ('CreationDate','ModDate','Pages')}
 elif ext=='xml':
  if b'<!DOCTYPE' in data.upper(): ret['xml']='doctype skipped';return ret
  try:
   t=ET.fromstring(data)
   ret['clock_fields']={z.tag.split('}')[-1]:(z.text or '').strip()[:100] for z in t.iter()
    if z.tag.split('}')[-1] in ('AnnouncementDate','AuctionDate','IssueDate','CompetitiveClosingTime','NonCompetitiveClosingTime','ReleaseTime') and len(z)==0}
  except ET.ParseError:ret['xml']='not parsed'
 return ret
EXT=('xml',) if '--xml-only' in sys.argv else ('pdf','xml')
with tempfile.TemporaryDirectory() as d:
 dr=Path(d)
 with ThreadPoolExecutor(max_workers=1) as ex:
  fs={(n,e):ex.submit(fetch,n,e,dr) for n in NAMES for e in EXT}
  print(json.dumps({n:{e:fs[(n,e)].result() for e in EXT} for n in NAMES},indent=2))
