import urllib.request,csv,json,hashlib,concurrent.futures
from datetime import datetime
from pathlib import Path
src={'cboe':'https://cdn-api.cboe.com/api/global/us_indices/daily_prices/GVZ_History.csv','fred':'https://fred.stlouisfed.org/graph/fredgraph.csv?id=GVZCLS&cosd=2017-01-01&coed=2021-12-31','fred_table':'https://fred.stlouisfed.org/data/GVZCLS.txt'}
def run(name,url):
 rows={};last=''
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Accept-Encoding':'identity'}),timeout=7) as f:
   reader=(l.decode('utf-8-sig').strip() for l in f)
   if name=='fred_table':
    def split(lines):
     for line in lines:
      if len(line)>10 and line[0:4].isdigit() and line[4]=='-' and line[7]=='-':yield line.split()
    data=split(reader);idx=1
   else:
    data=csv.reader(reader);h=next(data);idx=h.index('CLOSE') if 'CLOSE' in h else 1
   for r in data:
    if not r:continue
    d=datetime.strptime(r[0],'%m/%d/%Y' if '/' in r[0] else '%Y-%m-%d').date().isoformat()
    assert d>last;last=d
    if d>='2022-01-01':break
    if d<'2017-01-01' or r[idx] in ('','.'):continue
    assert float(r[idx])>0;rows[d]=float(r[idx])
  path=Path(name+'_2017_2021.csv');path.write_text(''.join(f'{k},{v:.6f}\n' for k,v in rows.items()))
  return name,{'rows':len(rows),'first':min(rows),'last':max(rows),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()},rows
 except (AssertionError,ValueError,OSError) as exc:return name,{'error':type(exc).__name__,'detail':str(exc)},{}
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 got=list(pool.map(lambda p:run(*p),src.items()))
out={k:s for k,s,_ in got};out['comparisons']={}
for i,(k,s,u) in enumerate(got):
 if not u:continue
 for j,_,v in got[i+1:]:
  if not v:continue
  com=u.keys()&v.keys()
  out['comparisons'][k+'_'+j]=dict(shared=len(com),disagree=sum(u[x]!=v[x] for x in com),left_only=len(u.keys()-v.keys()),right_only=len(v.keys()-u.keys()))
print(json.dumps(out))
