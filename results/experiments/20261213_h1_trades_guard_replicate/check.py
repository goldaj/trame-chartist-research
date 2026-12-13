from datetime import datetime,timezone
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import json,sys
DAYS={
 "2021-11-01":"730fa05fe2abb736601bdd634c13752a63d4d7b3b6756d713ba37adf65a51145",
 "2021-11-08":"b29a2cbbb7338b4033738d61171d4c630b1a0b971369e056e76b61ef5997b7dd",
 "2021-11-22":"11a4081001727b4a0d478124c80d67500deb60b2ef7cc4caa63e0e102fab340f",
}
def load(name,p):
    spec=spec_from_file_location(name,p)
    m=module_from_spec(spec);spec.loader.exec_module(m);return m
def main(argv):
    a=Path(__file__).resolve().parent
    bridge=load("bridge",argv[3] if len(argv)==5 else a.parent/"20261212_h1_executed_volume_minute_bridge/check.py")
    guard=load("guard",argv[4] if len(argv)==5 else a.parent/"20261213_h1_trades_end_guard/check.py")
    bridge.check();guard.check()
    if argv and argv[0]=="--fixtures":
        print(json.dumps({"fixtures":True}))
        return
    d,trades,klines=argv[:3]
    assert d in DAYS and Path(trades).name=="BTCUSDT-trades-"+d+".zip"
    o=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp()*1000)
    end=o+24*guard.H
    K=bridge.minute(bridge.data(klines,bridge.KLINES),o,end)
    T,g,ties=bridge.trade(bridge.data(trades,DAYS[d]),o,end)
    B=bridge.compare(T,K)
    gate=len(K)==len(T)==1440 and g==0 and B["admitted"]==1440
    count=sum(v["n"] for v in T.values()); del K,T
    if not gate:
        print(json.dumps(dict(date=d,gate=False,matches=B,ties=ties)))
        raise SystemExit(2)
    R=guard.summary(guard.compute(guard.data(trades,DAYS[d]),o,guard.H,24))
    assert R["hours"]==24 and R["trades"]==count
    print(json.dumps(dict(date=d,gate=True,matches=B,ties=ties,guard=R)))
if __name__=="__main__":main(sys.argv[1:])
