import calendar,datetime as dt,json,hashlib,subprocess,sys,math
from pathlib import Path
D=Path(sys.argv[1]);D.mkdir(parents=True,exist_ok=True);out=[]
for m in (8,9,11,12):
 n=calendar.monthrange(2019,m)[1]*24;start=int(dt.datetime(2019,m,1,tzinfo=dt.timezone.utc).timestamp());end=start+(n-1)*3600
 url=f"https://www.bitstamp.net/api/v2/ohlc/ethusd/?step=3600&limit={n}&start={start}&end={end}&exclude_current_candle=true"
 f=D/f"2019-{m:02}.json";r=subprocess.run(["curl","-fsS","--max-time","8",url,"-o",str(f),"-w","%{http_code}"],capture_output=True,text=True);z=dict(month=f"2019-{m:02}",expected=n,url=url,http=r.stdout,code=r.returncode)
 if r.returncode:out.append(z);break
 raw=f.read_bytes();data=json.loads(raw)["data"];assert data["pair"]=="ETH/USD";a=data["ohlc"];t=[int(x["timestamp"]) for x in a];expected=set(range(start,end+1,3600));actual=set(t);z.update(sha=hashlib.sha256(raw).hexdigest(),bytes=len(raw),rows=len(a),unique=len(actual),missing=len(expected-actual),extra=len(actual-expected),zero_volume=sum(float(x["volume"])==0 for x in a),ordered=all(t[i+1]>t[i] for i in range(len(t)-1)))
 for x in a:
  o,h,l,c,v=[float(x[k]) for k in ("open","high","low","close","volume")];assert 0<l<=min(o,c)<=max(o,c)<=h and v>=0 and all(map(math.isfinite,(o,h,l,c,v)))
 z["ohlc"]="PASS";out.append(z)
 if z["missing"] or z["extra"] or z["unique"]!=z["rows"] or not z["ordered"]:break
print(json.dumps(out,indent=2))
