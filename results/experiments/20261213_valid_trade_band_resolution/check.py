from decimal import Decimal as D, ROUND_FLOOR, localcontext
from collections import Counter
import csv, io, json, math, sys, zipfile
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
TRADES="5f13993f85d76c1c37b12898b4d77adae43842296a0e283ffc6cd78aa53b6455"
START=int(datetime(2021,11,15,tzinfo=timezone.utc).timestamp()*1000)
MIN=60000
GRIDS=[(w,k) for w in (5,10,20) for k in (0,.5)]
def bins(p,o):
    log=math.log(float(p/o))*10000
    high=None;L=[]
    if p==o:return (0,)*len(GRIDS)
    for w,f in GRIDS:
        q=log/w+f
        if abs(q-round(q))<1e-8:
            if high is None:
                with localcontext() as ctx:
                    ctx.prec=50
                    high=(p/o).ln()*10000
            L.append(int((high/D(w)+D(f)).to_integral_value(rounding=ROUND_FLOOR)))
        else:
            L.append(math.floor(q))
    return tuple(L)
def check():
    p,o=D("100.01"),D("100")
    assert bins(p,o)==bins(p*19,o*19)==(0,)*6
    assert bins(o,o)==(0,)*6 and bins(D("99.999"),o)==(-1,0,-1,0,-1,0)
    with localcontext() as c:
        c.prec=50
        eps=D("1e-13")
        assert bins((D(".001")-eps).exp(),D(1))[2]==0
        assert bins((D(".001")+eps).exp(),D(1))[2]==1
    r=[(1,D("100"),D("1"),START),(2,D("101"),D("2"),START+1)]
    z=compute(r,expected=1)
    assert z["trades"]==2
    assert all(abs(q-1/3)<1e-14 and multi==1 for q,multi in z["grid"])
def rows(path):
    assert sha256(Path(path).read_bytes()).hexdigest()==TRADES
    with zipfile.ZipFile(path) as F:
        m=F.namelist();assert len(m)==1 and m[0].endswith(".csv")
        with F.open(m[0]) as z:
            for i,px,vol,quote,ms,*flags in csv.reader(io.TextIOWrapper(z,encoding="utf-8",newline="")):
                if i.lower() in ("id","trade_id"):continue
                yield int(i),D(px),D(vol),int(ms)
def compute(rows,expected):
    cont=None;ts0=START;n=i0=0;last=START
    total=D(0);mult=[0]*6;outside=[D(0)]*6;span=0
    def flush(a,cat,lastbin,v):
        for j,c in enumerate(cat):
            assert sum(c.values())==v
            mult[j]+=int(len(c)>1)
            outside[j]+=v-c[lastbin[j]]
    for i,px,vol,ms in rows:
        assert START<=ms<START+1440*MIN and ms>=last and vol>0 and px>0
        if n>0:assert i==i0+1
        i0=i;last=ms;n+=1
        t=(ms-START)//MIN
        if t!=cont:
            if cont is not None:flush(cont,cat,lastbin,v)
            assert t==span
            span+=1;cont=t;o=px;cat=[Counter() for _ in GRIDS];v=D(0)
        v+=vol;total+=vol;lastbin=bins(px,o)
        for j,k in enumerate(lastbin):cat[j][k]+=vol
    assert cont is not None and span==expected
    flush(cont,cat,lastbin,v)
    return dict(minutes=span,trades=n,grids=GRIDS,grid=[(float(v/total),m) for v,m in zip(outside,mult)])
if __name__=="__main__":
    check()
    z=compute(rows(sys.argv[1]),1440)
    assert abs(z["grid"][2][0]-(1-.6056720851805519))<1e-14 and z["grid"][2][1]==1364
    print(json.dumps(z))
