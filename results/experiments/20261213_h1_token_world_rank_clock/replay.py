import csv, zipfile, hashlib, sys, json, bisect
from datetime import datetime,timezone
from pathlib import Path
from xml.etree import ElementTree as ET
import numpy as np
import math
from collections import Counter
from fractions import Fraction
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
H=3600;D=24*H
T=lambda s:int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def verify(f,s):assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==s
def prices(folder,pair,extra=None):
    Z={};rejected=0
    for y,m in [(2021,k) for k in range(1,13)]:
        path=Path(folder)/f"{pair}-1h-{y}-{m:02d}.zip"
        if not path.is_file() and extra:path=Path(extra)/path.name
        pin=Path(str(path)+".CHECKSUM").read_text().split()[0];verify(path,pin)
        lo=T(f"{y}-{m:02d}-01");hi=T(f"{y}-{m+1:02d}-01") if m<12 else B(y+1)
        with zipfile.ZipFile(path) as a:
            assert len(a.namelist())==1
            prev=-1
            for row in csv.reader(a.read(a.namelist()[0]).decode().splitlines()):
                if row[0]=="open_time":continue
                t=int(row[0]);assert lo*1000<=t<hi*1000 and t>prev
                prev=t
                if t%(H*1000) or int(row[6])!=t+H*1000-1:
                    rejected+=1;continue
                key=t//1000+H;assert key not in Z
                Z[key]=Fraction(row[4]);assert Z[key]>0
    return Z,rejected

if __name__=="__main__":
    dirs=sys.argv[1:]
    pairs=("BTCUSDT","ETHUSDT","PAXGUSDT")
    inputs=[prices(d,p,dirs[3] if p=="ETHUSDT" else None) for d,p in zip(dirs,pairs)]
    stocks=[x[0] for x in inputs];rejected=dict(zip(pairs,[x[1] for x in inputs]))
    s=Counter();margins=[[],[],[]]
    sign=lambda x,y:int(x>y)-int(x<y)
    links=[(0,1),(0,2),(1,2)]
    key=lambda row:tuple(sign(row[a],row[b]) for a,b in links)
    checks=0
    for t in range(T("2021-01-01"),T("2022-01-01"),H):
        if not all(t-k*H in z for k in (1,2,25,26) for z in stocks):continue
        X=[z[t-H]/z[t-25*H] for z in stocks];Y=[z[t-2*H]/z[t-26*H] for z in stocks]
        Z=X[:2]+Y[2:];s["n"]+=1
        a,b,c=map(key,(X,Y,Z))
        for i,k in enumerate(("BTC_ETH","BTC_PAXG","ETH_PAXG")):
            s[k+"_common_changed"]+=int(a[i]!=b[i])
            s[k+"_paxg_only_changed"]+=int(a[i]!=c[i])
            s[k+"_strict_reverse_common"]+=int(a[i]*b[i]<0)
            s[k+"_strict_reverse_paxg_only"]+=int(a[i]*c[i]<0)
        s["common_rank_changed"]+=int(a!=b);s["paxg_only_rank_changed"]+=int(a!=c)
        s["both_changed"]+=int(a!=b and a!=c)
        s["common_equalities"]+=int(0 in a or 0 in b)
        s["async_equalities"]+=int(0 in c)
        s["paxg_only_not_common"]+=int(a==b and a!=c)
        s["common_not_paxg_only"]+=int(a!=b and a==c)
        for i,row in enumerate((X,Y,Z)):
            margins[i].append(min(abs(math.log(float(row[x]/row[y]))) for x,y in links)*10000)
        delta=abs(math.log(float(X[2]/Y[2])))
        for i in (0,1):
            bound=abs(math.log(float(X[i]/Y[2])))>delta+1e-14
            checks+=1
            if bound:
                assert a[i+1]==c[i+1] and c[i+1]!=0
                s["pair_certified_ex_post"]+=1
            else:
                s["pair_not_certified"]+=1
                s["uncertified_pair_changed"]+=int(a[i+1]!=c[i+1])
    print(json.dumps({"counts":dict(s),"rejected":rejected,"certificate_checks":checks,"margin_medians_bp":np.median(margins,axis=1).tolist()},indent=2))
