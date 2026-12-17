"""Reproduce the exact pre-2022 FX input from the normalized H1 gzip member."""
import csv,datetime as dt,gzip,hashlib,sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
src,dst=map(Path,sys.argv[1:3])
start=dt.datetime(2017,1,1,tzinfo=dt.timezone.utc)
stop=dt.datetime(2022,1,1,tzinfo=dt.timezone.utc)
v=bytearray([255])*int((stop-start).total_seconds()//3600)
with gzip.open(src,'rt',encoding='utf-8-sig',newline='') as f:
 for row in csv.DictReader(f):
  stamp=row["open_time_utc"]
  if stamp<'2017-01-01':continue
  if stamp>='2022-01-01':break
  op=dt.datetime.fromisoformat(stamp)
  close=dt.datetime.fromisoformat(row["close_time_utc"])
  offset=int((op-start).total_seconds())
  assert offset%3600==0 and (close-op).total_seconds()==3600
  i=offset//3600
  assert row['instrument_id']=='HISTDATA_USDJPY_BID_QUOTE' and v[i]==255
  qty=(10000*(Decimal(row['close'])/Decimal(row['open'])-1)).to_integral_value(rounding=ROUND_HALF_UP)
  v[i]=127+min(127,max(-127,int(qty)))
h=hashlib.sha256(v).hexdigest()
assert h=='d1a384fb0c65c0e67a11a36398f8a2910db4b50d39c35af7e6cf2ca9f19fa6e6',h
dst.write_bytes(gzip.compress(v,mtime=0))
