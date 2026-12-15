from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json,re,subprocess,xml.etree.ElementTree as ET
BASE='https://www.treasurydirect.gov/xml/'
NAMES='R_20210112_3 R_20210210_3 R_20210310_2 R_20210412_4 R_20210512_2 R_20210609_2 R_20210712_4 R_20210811_2 R_20210908_2 R_20211012_3 R_20211109_1 R_20211208_2'.split()
KEEP={'CUSIP','Cusip','AuctionDate','AnnouncementDate','IssueDate','MaturityDate','SecurityTerm','SecurityType','OriginalSecurityTerm','SecurityDescription','Reopening','InflationIndexedSecurity','InflationIndexSecurity','CompetitiveClosingTime','ReleaseTime'}
def fetch(n):
 url=BASE+n+'.xml'
 # The fiscal API query can be used to enumerate this list independently.
 r=subprocess.run(['curl','-fsSL','--max-time','10','--max-filesize','100000',url],capture_output=True,timeout=12)
 if r.returncode:return {'url':url,'exit':r.returncode,'error':r.stderr.decode(errors='replace')[:140]}
 if b'<!DOCTYPE' in r.stdout.upper():return {'url':url,'error':'unexpected doctype'}
 doc=ET.fromstring(r.stdout)
 a={z.tag.split('}')[-1]:(z.text or '').strip() for z in doc.iter() if z.tag.split('}')[-1] in KEEP and not len(z)}
 assert a['AuctionDate'].replace('-','')==n[2:10] and a['AuctionDate'].startswith('2021-')
 return {'url':url,'sha256':sha256(r.stdout).hexdigest(),'fields':a}
with ThreadPoolExecutor(max_workers=4) as ex:
 print(json.dumps(dict(zip(NAMES,ex.map(fetch,NAMES))),indent=2))
