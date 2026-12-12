import csv, io, json, math, sys, zipfile
from decimal import Decimal as D
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
TRADES="5f13993f85d76c1c37b12898b4d77adae43842296a0e283ffc6cd78aa53b6455"
KLINES="cb4cf36e1590663a803b28261189a719fd00bc1d8eef672378df02a934862df2"
START=int(datetime(2021,11,15,tzinfo=timezone.utc).timestamp()*1000)
MIN=60000
def data(path,pin):
    assert sha256(Path(path).read_bytes()).hexdigest()==pin
    with zipfile.ZipFile(path) as f:
        names=f.namelist()
        assert len(names)==1 and names[0].endswith(".csv")
        with f.open(names[0]) as z:
            yield from csv.reader(io.TextIOWrapper(z,encoding="utf-8",newline=""))
def bar(p,t):
    return math.floor(math.log(float(p/t))/.001)
def trade(rows,start,stop):
    out={};i0=-1;m0=-1;gap=0;ties=0
    for i,px,vol,quote,ms,*flags in rows:
        if i.lower() in ("id","trade_id"):continue
        i,ms=int(i),int(ms);p,v=D(px),D(vol)
        assert i>i0 and start<=ms<stop and ms>=m0 and p>0 and v>0
        if i0>=0:gap+=i-i0-1;ties+=int(ms==m0)
        i0,m0=i,ms
        k=ms//MIN*MIN
        r=out.setdefault(k,dict(ohlc=[p,p,p,p],vol=D(0),n=0,bands={},first={}))
        r["ohlc"][1]=max(r["ohlc"][1],p);r["ohlc"][2]=min(r["ohlc"][2],p);r["ohlc"][3]=p
        r["vol"]+=v;r["n"]+=1
        b=bar(p,r["ohlc"][0])
        r["bands"][b]=r["bands"].get(b,D(0))+v
        u=r["first"].setdefault(b,[ms,v,v,v,v])
        if u[0]==ms and r["bands"][b]!=v:
            u[1]=min(u[1],v);u[2]=max(u[2],v);u[3]+=v
    return out,gap,ties
def minute(rows,start,stop):
    out={}
    for r in rows:
        if r[0].lower() in ("open_time","opentime"):continue
        k=int(r[0])
        if not start<=k<stop:continue
        assert k%MIN==0 and int(r[6])==k+MIN-1 and k not in out
        out[k]=[list(map(D,r[1:5])),D(r[5]),int(r[8])]
    return out
def compare(T,K):
    keys=sorted(T.keys()&K.keys())
    def match(a,b):return [a["ohlc"]==b[0],a["vol"]==b[1],a["n"]==b[2]]
    M=[match(T[k],K[k]) for k in keys]
    ok=[T[k] for k,p in zip(keys,M) if all(p)]
    A=[[D(0),D(0),D(0),D(0),D(0)] for _ in range(1)][0];diff=amb=0
    for r in ok:
        close=bar(r["ohlc"][3],r["ohlc"][0])
        assert sum(r["bands"].values())==r["vol"]
        A[0]+=r["vol"];A[1]+=r["bands"][close]
        lo,hi,pa=[sum(s[k] for s in r["first"].values()) for k in (1,2,3)]
        assert 0<lo<=hi<=pa<=r["vol"]
        A[2]+=lo;A[3]+=hi;A[4]+=pa
        diff+=int(len(r["bands"])>1);amb+=int(lo!=hi)
    return dict(minutes_trade=len(T),minutes_kline=len(K),appaired=len(keys),matches=[sum(x) for x in zip(*M)] if M else [0]*3,
        admitted=len(ok),profile_diff=diff,first_tie_ambiguous=amb,
        volume_shares=[float(z/A[0]) for z in A[1:]] if ok else [])
def check():
    x=[["1","100","0.1","10","0"],["2","100","0.2","20","0"],["3","101","0.4","40.4","59999"],["4","99","0.2","19.8","60000"]]
    T,g,t=trade(x,0,120000)
    assert len(T)==2 and g==0 and t==1
    assert T[0]["vol"]==D("0.7") and T[0]["first"][0][1:4]==list(map(D,["0.1","0.2","0.3"]))
    z=compare(T,{0:[[D(100),D(101),D(100),D(101)],D("0.7"),3]})
    assert z["admitted"]==1 and z["profile_diff"]==1 and z["first_tie_ambiguous"]==1
    try:trade([x[0],x[0]],0,MIN)
    except AssertionError:pass
    else:raise AssertionError("duplicate accepted")
if __name__=="__main__":
    check()
    if len(sys.argv)==1: print(json.dumps({"fixtures":True}))
    else:
        end=START+1440*MIN
        K=minute(data(sys.argv[2],KLINES),START,end)
        assert len(K)==1440
        T,g,t=trade(data(sys.argv[1],TRADES),START,end)
        print(json.dumps(dict(gaps_in_trade_ids=g,tied_trade_timestamps=t,compare=compare(T,K))))
