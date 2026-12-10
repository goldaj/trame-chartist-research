"""Range ambiguity for BTC in PAXG from separately timestamped bars."""
import csv,io,json,zipfile
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.venueglyph_h1 import tape as btc_tape
from research.token_grammar.wickchoir import summary
from research.s3r_exotic.ethphase_source import time_month,next_month
MONTHS=[f"2020-{i:02}" for i in range(9,13)]+[f"2021-{i:02}" for i in range(1,13)]
def load(folder):
    prices={};pins={};rejected=0;zero=0;size=0;seen=set()
    for m in MONTHS:
        n=f"PAXGUSDT-1h-{m}.zip";f=(folder/n).read_bytes();c=(folder/(n+".CHECKSUM")).read_bytes()
        pin,fn=c.decode("ascii").strip().split();assert fn.lstrip("*")==n and sha256(f).hexdigest()==pin
        size+=len(f)+len(c);lo=time_month(m);hi=time_month(next_month(m));pins[m]=pin
        with zipfile.ZipFile(io.BytesIO(f)) as z:
            csvname=n.removesuffix(".zip")+".csv"
            assert z.namelist()==[csvname] and z.getinfo(csvname).file_size<1_000_000
            with z.open(csvname) as stream:
                for r in csv.reader(io.TextIOWrapper(stream,encoding="ascii")):
                    s,e=int(r[0]),int(r[6]);t=s//1000+tr.H1
                    o,h,l,c,v=map(float,r[1:6])
                    if not (s%(tr.H1*1000)==0 and lo<=s//1000<hi and e==t*1000-1 and v>=0
                            and np.isfinite([o,h,l,c,v]).all() and 0<l<=min(o,c)<=max(o,c)<=h):
                        rejected+=1;continue
                    assert t not in seen;seen.add(t)
                    if v==0:zero+=1;continue
                    prices[t]=(o,h,l,c)
    assert size<900_000
    return prices,pins,rejected,zero,size
from collections import Counter

def bounds(b,g):
    _,h,l,_=np.log(b);_,H,L,_=np.log(g)
    return (max(h-H,l-L),h-L,l-H,min(h-H,l-L))

def run():
    assert np.allclose(bounds((4,6,2,4),(4,6,2,4)),(0,np.log(3),-np.log(3),0))
    root=Path(".");b,bp,rej=btc_tape(root/"crossvenue02");g,gp,ng,z,_=load(root/"gold803/source")
    valid=b.keys()&g.keys();o={}
    for t in (0.003,0.006,0.012):
        c=Counter()
        for d in sorted(valid):
            prev=d-tr.H1
            if prev not in valid:continue
            u0,u1,l0,l1=bounds(b[d],g[d])
            a=np.log(b[prev][3])-np.log(g[prev][3])
            assert u0<=u1+1e-14 and l0<=l1+1e-14
            possibleU=u1>=a+t;possibleL=l0<=a-t
            certainU=u0>=a+t;certainL=l1<=a-t
            assert not(certainU and not possibleU or certainL and not possibleL)
            c["n"]+=1
            c["both_possible"]+=possibleU and possibleL
            c["both_certain"]+=certainU and certainL
            c["at_least_one_ambiguous"]+=(possibleU!=certainU or possibleL!=certainL)
            c["upper_ambiguous"]+=possibleU!=certainU
            c["lower_ambiguous"]+=possibleL!=certainL
        o[str(t)]={k:int(v) for k,v in c.items()}
    return dict(paxg_pins=gp,btc_pins=bp,results=o)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
