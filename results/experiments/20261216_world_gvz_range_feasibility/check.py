import urllib.request,re,json,csv,hashlib
from datetime import datetime
u="https://cdn-api.cboe.com/api/global/us_indices/daily_prices/GVZ_History.csv"
out={"url":u,"request_range":"bytes=0-2047","values_saved":False}
try:
 with urllib.request.urlopen(urllib.request.Request(u,headers={"Range":"bytes=0-2047","Accept-Encoding":"identity"}),timeout=10) as r:
  cr=r.headers.get("Content-Range")
  out.update(status=r.status,content_range=cr,content_type=r.headers.get("Content-Type"),body_read=False)
  if r.status==206 and cr and re.fullmatch(r"bytes 0-2047/[0-9]+",cr):
   raw=r.read(2048);out["body_read"]=True
   assert len(raw)==2048
   lines=raw.decode("utf-8-sig").rsplit("\n",1)[0].splitlines()
   dat=list(csv.DictReader(lines));assert dat
   ix=next(k for k in dat[0] if k.lower()=="date")
   t=[datetime.strptime(d[ix],"%m/%d/%Y").date().isoformat() for d in dat]
   assert t==sorted(set(t)) and t[-1]<"2022-01-01"
   out.update(checked_dates=len(t),first=t[0],last=t[-1],prelaunch=sum(x<"2008-08-01" for x in t),response_sha256=hashlib.sha256(raw).hexdigest())
except Exception as e:
 out.update(error=type(e).__name__,status=getattr(e,"code",out.get("status",None)))
print(json.dumps(out,indent=2))
