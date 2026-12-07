"""H1-301: compare aggregate spot transactions to a cached kline archive."""
import argparse,csv,json
from collections import Counter
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from research.s3r_exotic.printtape_h1_300 import PIN,ZIP,START
PROTOCOL="d1ea0ec9fd012206ed64f4ba935a62f68fbd15ca"
CANDLE_SHA="41cb84ccff03d5372f22e7502a1c563dd7b3b15347fe086b16daa98aced7a179"
HOUR=3600000
FIELDS=("open","high","low","close","volume","quote_volume","trades","taker_buy","taker_quote")

def tape(rows,start):
    result={}
    for row in rows:
        ident,p,q,lo,hi,t,m,b=row
        p,q=Decimal(p),Decimal(q)
        n=int(hi)-int(lo)+1
        ms=int(t)
        assert start<=ms<start+24*HOUR
        k=(ms//HOUR)*HOUR
        buy=q if m.lower()=="false" else Decimal(0)
        if k not in result: result[k]=[p,p,p,p,q,p*q,n,buy,p*buy]
        else:
            c=result[k]
            c[1],c[2],c[3],c[4],c[5],c[6],c[7],c[8]=max(c[1],p),min(c[2],p),p,c[4]+q,c[5]+p*q,c[6]+n,c[7]+buy,c[8]+p*buy
    return result

def candles(rows,start):
    result={}
    for row in rows:
        k=int(row[0])
        if k>=start+24*HOUR: break
        if k<start: continue
        assert k not in result and k%HOUR==0 and int(row[6])==k+HOUR-1
        result[k]=[*map(Decimal,row[1:6]),Decimal(row[7]),int(row[8]),*map(Decimal,row[9:11])]
    return result

def check():
    def row(price,qty,lo,hi,ms,m):
        return ["1",str(price),str(qty),str(lo),str(hi),str(ms),m,"True"]
    q=tape([row(4,3,7,9,0,"True"),row(5,2,10,10,0,"False"),row(8,1,11,11,HOUR,"False")],0)
    assert q=={0:[4,5,4,5,5,22,4,2,10],HOUR:[8,8,8,8,1,8,1,1,8]}

def run(out):
    check()
    agg=Path("printclock_sources")/ZIP
    bars=Path("crossvenue02/BTCUSDT-1h-2019-01.zip")
    for p,s in ((agg,PIN),(bars,CANDLE_SHA)): assert sha256(p.read_bytes()).hexdigest()==s
    def load(p,reader):
        with ZipFile(p) as z:
            m=z.infolist()
            assert len(m)==1 and m[0].filename==p.stem+".csv" and m[0].file_size<=64*2**20
            with z.open(m[0]) as member:
                return reader(csv.reader(line.decode("ascii") for line in member),START)
    aa,bb=load(agg,tape),load(bars,candles)
    common=sorted(aa.keys()&bb.keys())
    eq=Counter({k:0 for k in FIELDS})
    all_eq=0
    for t in common:
        both=[a==b for a,b in zip(aa[t],bb[t])]
        eq.update(dict(zip(FIELDS,map(int,both))))
        all_eq+=int(all(both))
    r=dict(protocol=PROTOCOL,match_exact_by_field=dict(eq),matched_hours=len(common),exact_all=all_eq,
      tape_hours=len(aa),candle_hours=len(bb),tape_sha256=PIN,candle_sha256=CANDLE_SHA,
      trained=False,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    print(json.dumps(r,sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args().out)
