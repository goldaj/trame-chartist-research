import json,lzma,struct,subprocess
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
root="https://datafeed.dukascopy.com/datafeed/USDCNH/"
keys=["2014/06/11/06","2014/06/15/06","2021/00/04/02","2021/00/04/06","2021/06/05/02","2021/06/05/06","2021/06/03/02","2021/06/03/06"]
out={}
with TemporaryDirectory() as d:
 for k in keys:
  f=Path(d)/"raw";f.unlink(missing_ok=True)
  c=subprocess.run(["curl","-sS","--connect-timeout","3","--max-time","5","--max-filesize","500000","-w","%{http_code}","-o",str(f),root+k+"h_ticks.bi5"],capture_output=True,text=True)
  raw=f.read_bytes() if f.exists() else b""
  row={"http":c.stdout,"rc":c.returncode,"bytes":len(raw)}
  if c.returncode==0 and c.stdout=="200" and raw:
   try:
    buf=lzma.decompress(raw)
    z=list(struct.iter_unpack(">IIIff",buf))
    if z:
     tt=[a[0] for a in z]
     row|={"sha256":sha256(raw).hexdigest(),"ticks":len(z),"monotone":all(a<=b for a,b in zip(tt,tt[1:])),"hour_ok":min(tt)>=0 and max(tt)<3600000,"crossed":sum(a[1]<a[2] for a in z)}
   except (lzma.LZMAError,struct.error):row["invalid"]=True
  out[k]=row
print(json.dumps(out,indent=2))
