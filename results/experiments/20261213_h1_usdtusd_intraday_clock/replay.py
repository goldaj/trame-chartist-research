from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import math,json,sys
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.s3r_exotic.binance_full import load_month
H=3600
def t(s):return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def main(path):
    b=Path(path).read_bytes();r=json.loads(b);start,end=t("2020-03-01"),t("2020-04-01")
    k=[z[0] for z in r]
    assert k==sorted(set(k)) and all(start*1000<=x<end*1000 and x%(H*1000)==0 for x in k)
    assert all(len(z)==6 and np.isfinite(z).all() and min(z[1:])>0 and z[4]<=min(z[1:3])<=max(z[1:3])<=z[3] for z in r)
    d0=Path('d1-quote-direct/private.json').read_bytes()
    assert sha256(d0).hexdigest()=="aeb93ddebb0cc71a0dd6aa90c489ee722f03887a2afa4732997fcf387eeb52ed"
    daily={z[0]//1000:z for z in json.loads(d0) if start*1000<=z[0]<end*1000}
    assert len(daily)==31
    opened={z[0]//1000:z for z in r}
    good={day for day in daily if all(day+i*H in opened for i in range(24))}
    check={name:0 for name in ('open_match','close_match','vol_match')}
    for day in good:
        s=[opened[day+i*H] for i in range(24)];v=daily[day]
        check['open_match']+=s[0][1]==v[1];check['close_match']+=s[-1][2]==v[2]
        check['vol_match']+=math.isclose(sum(z[5] for z in s),v[5],rel_tol=1e-6)
    F={x+H:z[2] for x,z in opened.items()}
    def j(c):return ((c-1)//86400)*86400
    f=catalog(F);f2=catalog({c:v for c,v in F.items() if j(c) in good})
    pins=json.loads(Path("exotic629/a/metrics.json").read_text())["binance_sources"];m='2020-03'
    inf,bb=load_month(Path("crossvenue02"),m,False);assert inf==pins[m]
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1);bh=dict(zip(ht,hx[:,3]));X=[]
    for c in sorted(F):
      if all(q in F for q in (c,c-H,c-2*H)) and all(q in bh and q in bb for q in (c,c-H)):
        a,b=float(bb[c]),float(bb[c-H])
        X.append((bh[c]>bh[c-H],a>b,a*F[c]>b*F[c-H],a*F[c-H]>b*F[c-2*H]))
    (target,unadjusted,sync,lag)=np.array(X,bool).T
    def counts(a):
        err=a!=target;old=unadjusted!=target
        return dict(n_disagree=int(err.sum()),corrected=int((old&~err).sum()),added=int((~old&err).sum()))
    print(json.dumps(dict(expected_hourly=744,verified=len(F),fully_covered_days=len(good),daily_agreement=check,
       parity=f,parity_complete_days_only=f2,n_comparison=len(X),raw=counts(unadjusted),converted=counts(sync),lag=counts(lag),
       sha256=sha256(Path(path).read_bytes()).hexdigest(),bitstamp_sha=tr.SOURCE,binance_pin=inf),indent=2))
def catalog(F):
    d=[abs(10000*math.log(v/F[x-H])) for x,v in F.items() if x-H in F]
    return dict(n=len(d),ge5=sum(z>=5 for z in d))
if __name__=="__main__":main(sys.argv[1])