from pathlib import Path
import urllib.request,urllib.parse,re,sys,io,zipfile
URL='https://alfred.stlouisfed.org/series/downloaddata?seid=WEI'
calendar=Path(sys.argv[1]).read_text().split('Release Dates:')[-1]
dates=sorted({d for d in re.findall(r'^\s*(\d{4}-\d{2}-\d{2})\s*$',calendar,re.M) if d<'2022-01-01'})
assert len(dates)==175
d=Path(sys.argv[2])
for j in range(0,len(dates),40):
 q=dates[j:j+40]
 form={'entered_vintage_dates':' '.join(q),'obs_start_date':'2020-03-01','obs_end_date':'2021-12-30','units':'lin','file_type':'2','file_format':'csv','download_data':''}
 payload=urllib.parse.urlencode({f'form[{k}]':v for k,v in form.items()}).encode()
 try:
  with urllib.request.urlopen(urllib.request.Request(URL,data=payload),timeout=7) as h:b=h.read()
  assert zipfile.is_zipfile(io.BytesIO(b))
  (d/f'batch{j:03}.zip').write_bytes(b)
 except Exception as e:
  print(j,type(e).__name__,str(e))
