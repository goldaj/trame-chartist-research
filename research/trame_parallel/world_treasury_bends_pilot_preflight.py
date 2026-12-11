"""WORLD diagnostic after Treasury support assertion; no BTC labels."""
from datetime import datetime,timezone
import json
import numpy as np
from research.trame_parallel.world_treasury_bends_pilot import releases,features
def main():
    x=releases();utc=timezone.utc;stamp=lambda y:int(datetime(y,1,1,tzinfo=utc).timestamp())
    out={}
    for hours in (1,24):
        unit=hours*3600;t=np.arange(stamp(2015),stamp(2022),unit)
        a,b,*_=features(x,t,0);d,e,*_=features(x,t,1)
        out[hours]={}
        for name,m in [("train",t<stamp(2017)-20*unit),("monitor",t>=stamp(2017))]:
            common=m&b&e;lo=m&b;hi=m&e
            out[hours][name]=dict(common=int(common.sum()),n=int(m.sum()),primary=int(lo.sum()),delayed=int(hi.sum()),primary_sessions_common=len(set(a[common])),primary_sessions=len(set(a[lo])),delayed_sessions_common=len(set(d[common])))
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":main()
