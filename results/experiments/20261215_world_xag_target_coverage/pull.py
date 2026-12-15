from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,urlencode
import sys,subprocess,hashlib,zipfile,json
root=Path(sys.argv[1]);root.mkdir(parents=True,exist_ok=True)
class Form(HTMLParser):
 def __init__(self):super().__init__();self.inside=False;self.fields={};self.action=None
 def handle_starttag(self,t,attrs):
  d=dict(attrs)
  if t=='form':
   self.inside=d.get('id')=='file_down'
   if self.inside:self.action=d['action']
  if self.inside and t=='input' and d.get('type')=='hidden':self.fields[d['name']]=d['value']
 def handle_endtag(self,t):
  if t=='form':self.inside=False
out=[]
for yr in (2020,2021):
 page=f'https://www.histdata.com/download-free-forex-historical-data/?/ascii/1-minute-bar-quotes/xagusd/{yr}'
 f=root/f'XAGUSD-M1-{yr}.zip'
 if not f.exists():
  cp=subprocess.run(['curl','-fsSL','--max-time','12','--max-filesize','300000',page],check=True,capture_output=True,text=True)
  a=Form();a.feed(cp.stdout)
  assert a.action=='/get.php' and a.fields['datemonth']==str(yr) and a.fields['fxpair']=='XAGUSD'
  url=urljoin(page,a.action);assert urlsplit(url).hostname=='www.histdata.com'
  g=f.with_suffix('.zip.tmp')
  subprocess.run(['curl','-fsSL','--max-time','20','--max-filesize','7000000','-e',page,'-o',str(g),'--data-binary','@-',url],input=urlencode(a.fields).encode(),check=True)
  assert zipfile.is_zipfile(g);g.rename(f)
 with zipfile.ZipFile(f) as z:
  assert z.testzip() is None
  assert [n for n in z.namelist() if n.endswith('.csv')]==[f'DAT_ASCII_XAGUSD_M1_{yr}.csv']
 out.append(dict(year=yr,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
print(json.dumps(out))

