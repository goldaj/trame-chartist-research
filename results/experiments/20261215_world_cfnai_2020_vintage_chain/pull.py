import calendar, concurrent.futures, hashlib, subprocess, sys
from pathlib import Path
from urllib.parse import urlparse
import json
d=Path(sys.argv[1]); d.mkdir(parents=True,exist_ok=True)
def go(i):
 m=calendar.month_name[i].lower()
 f=d/f'{i:02}.pdf'
 u=f'https://www.chicagofed.org/-/media/publications/cfnai/2020/cfnai-{m}2020-pdf.pdf'
 try:
  if not f.exists():
   b=subprocess.run(['curl','-fsSL','--max-time','10','--max-filesize','1000000',u],check=True,capture_output=True).stdout
   if not b.startswith(b'%PDF'):return dict(month=i,url=u,ok=False,rejected='signature')
   f.write_bytes(b)
  b=f.read_bytes();assert b.startswith(b'%PDF')
  t=subprocess.run(['pdftotext','-layout',str(f),'-'],check=True,capture_output=True,text=True).stdout
  (d/f'{i:02}.txt').write_text(t)
  return dict(month=i,url=u,ok=True,sha256=hashlib.sha256(b).hexdigest())
 except (subprocess.CalledProcessError,subprocess.TimeoutExpired):
  return dict(month=i,url=u,ok=False,rejected='transport_or_extraction')
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as e:
 print(json.dumps(list(e.map(go,range(1,13))),indent=2))
