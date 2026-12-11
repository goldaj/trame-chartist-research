from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import lzma,struct,json,hashlib,sys
d=Path(sys.argv[1]);d.mkdir(exist_ok=True,parents=True)
routes={
 "xau_chart":"https://query1.finance.yahoo.com/v8/finance/chart/XAUUSD%3DX?period1=1626048000&period2=1627344000&interval=1d",
 "xau_bid_h1":"https://datafeed.dukascopy.com/datafeed/XAUUSD/2021/06/BID_candles_hour_1.bi5",
 "nvda_bid_h1":"https://datafeed.dukascopy.com/datafeed/NVDAUSUSD/2021/06/BID_candles_hour_1.bi5"}
def fetch(item):
 k,u=item
 try:
  with urlopen(Request(u,headers={"User-Agent":"TRAME research data check"}),timeout=10) as r:
   b=r.read(150001);assert r.geturl()==u and len(b)<=150000
  if k.endswith("h1"):
   dec=lzma.LZMADecompressor();rd=dec.decompress(b,max_length=150000)
   assert dec.eof and len(rd)%24==0
   rows=list(struct.iter_unpack(">5If",rd))
   good=sum(1 for t,o,c,l,h,v in rows if t%3600==0 and 0<l<=min(o,c)<=max(o,c)<=h and v>0)
   assert good>0
   info=dict(rows=len(rows),nonzero_valid=good)
  else:
   v=json.loads(b)["chart"]["result"][0]
   assert v["meta"]["symbol"]=="XAUUSD=X"
   info=dict(rows=len(v["timestamp"]),type=v["meta"]["instrumentType"])
  (d/k).write_bytes(b)
  return [k,dict(info,sha256=hashlib.sha256(b).hexdigest())]
 except Exception as e:return [k,dict(error=type(e).__name__,status=getattr(e,"code",None))]
with ThreadPoolExecutor(max_workers=3) as pool:
 print(json.dumps(dict(pool.map(fetch,routes.items())),indent=2))
