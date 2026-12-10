"""Reconstruct a two-field FX state from a common and a relative factor."""
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
from itertools import product
from math import log,log2
import json,sys
from research.trame_parallel.world_boc_lag import PIN,encode
def main(path):
    raw=Path(path).read_bytes()
    assert sha256(raw).hexdigest()==PIN
    series=[];last=None;prevrel=None
    for o in json.loads(raw)["observations"]:
        d=o["d"];assert "2017-05-01"<=d<="2021-12-31"
        u,c,e=(float(o[k]["v"]) for k in ("FXUSDCAD","FXCHFCAD","FXEURCAD"))
        v=(u/c,u/e)
        if last:
            a,b=(log(i/j) for i,j in zip(v,last))
            common,rel=(a+b)/2,(a-b)
            assert abs(a-common-rel/2)<1e-14 and abs(b-common+rel/2)<1e-14
            y=(encode(v[0]/last[0]),encode(v[1]/last[1]))
            q=lambda x: encoding(x)
            currel=q(rel)
            if prevrel is not None:
                series.append((d,y,dict(none=(),chf=(y[0],),eur=(y[1],),common=(q(common),),
                            rel=(currel,),joint=(q(common),currel),lag=(q(common),prevrel))))
            prevrel=currel
        last=v
    modes=series[0][2]
    models={k:defaultdict(Counter) for k in modes}
    hist={k:[0,0.] for k in modes}
    states=list(product((-1,0,1),repeat=2))
    n_train=n_test=0
    for d,y,m in series:
        if d<"2020-01-01":
            n_train+=1
            for k,v in m.items():models[k][v][y]+=1
        else:
            n_test+=1
            for k,v in m.items():
                c=models[k][v]
                # CHF and EUR inputs themselves reveal one state mechanically.
                allowed=[s for s in states if k not in ("chf","eur") or s[0 if k=="chf" else 1]==v[0]]
                z=min(allowed,key=lambda s:(-c[s],s))
                hist[k][0]+=int(z==y)
                hist[k][1]-=log2((c[y]+1)/(sum(c.values())+len(allowed)))
    print(json.dumps(dict(train=n_train,test=n_test,scores={
       k:dict(exact=i,cross_entropy_bits=b/n_test) for k,(i,b) in hist.items()}),sort_keys=True,indent=2))
def encoding(lograte):
    return int(lograte>.0005)-int(lograte<-.0005)
if __name__=="__main__":main(sys.argv[1])
