import json,sys
from pathlib import Path
from research.trame_parallel import h1_bitstamp_quotes_receive_clock as raw,h1_bitstamp_quote_dwell_matched as dwell
MONTHS={"02","05","08","12"}
def run(month,out):
 assert month in MONTHS
 raw.DAYS=tuple(f"{y}-{month}-01" for y in (2020,2021))
 tmp=raw.run(out)
 ok={d:x["sha256"] for d,x in tmp.items() if "sha256" in x}
 assert all(tmp[d]["counts"].get("receive_backwards",0)==0 for d in ok)
 print(json.dumps({"calendar_month":month,"source_qualification":tmp},sort_keys=True))
 if ok:
  dwell.PIN=ok
  dwell.main(out)
if __name__=="__main__":run(sys.argv[1],Path(sys.argv[2]))
