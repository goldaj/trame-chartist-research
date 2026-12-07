"""H1-306: bounded signed burst qualification using pinned execution tape."""
import argparse,csv,io,json
from collections import Counter,defaultdict
from hashlib import sha256
from pathlib import Path
from statistics import median
from zipfile import ZipFile
from research.s3r_exotic.printtape_h1_300 import PIN
PROTOCOL="063491a8250a9b79a85c22fab37033b1860774b0"
PINS={"2019-01-01":PIN,"2019-01-05":"41b38529aa0ee2d01698877703188686670c10c1eeaafe6433bdeef747cf9585","2019-01-16":"6e812f06042e48f7970f9ef919677bca1400b1959294e4fb2b1c798acd878e06"}
H=3600000
Q=60000

def select(rows,start):
    return [r for r in rows if start<=r[0]<start+H-1000]

def burst(r,strict):
    c=Counter(x[0] for x in r)
    fq=v=0
    n=0
    for (a,e,_),(b,f,q) in zip(r,r[1:]):
        if 0<b-a<20 and e==f and (not strict or c[a]==c[b]==1):
            fq+=f*q;v+=q;n+=1
    total=sum(x[2] for x in r)
    return (None if v==0 else fq/v),v/total,n

def permute(r):
    slots=defaultdict(list)
    for t,*trade in r: slots[t//Q].append(trade)
    return [(t,*slots[t//Q].pop()) for t,_,_ in r]

def check():
    t=[0,5,10,15,100,105]
    r=list(zip(t,[1,1,1,-1,-1,-1],[1]*6))
    s=list(zip(t,[-1,-1,-1,1,1,1],[1]*6))
    assert burst(r,True)[0]==1/3 and burst(s,True)[0]==-1/3
    assert burst(r+[r[-1]],True)[2]==2 and burst(r+[r[-1]],False)[2]==3
    assert select(r+[(H-1000,-1,100),(H,1,100)],0)==r
    assert Counter((k//Q,s,q) for k,s,q in permute(r))==Counter((k//Q,s,q) for k,s,q in r)

def analyze(path,pin):
    b=path.read_bytes()
    assert len(b)<=8*2**20 and sha256(b).hexdigest()==pin
    hours=defaultdict(list)
    with ZipFile(io.BytesIO(b)) as z:
        m=z.infolist()
        assert len(m)==1 and m[0].filename==path.stem+".csv" and m[0].file_size<=64*2**20
        with z.open(m[0]) as stream:
            for a in csv.reader(line.decode("ascii") for line in stream):
                t=int(a[5]); q=float(a[2]); s=1 if a[6].lower()=="false" else -1
                hours[t//H].append((t,s,q))
    parts=[]
    for h in sorted(hours):
        cut=select(hours[h],h*H)
        w=permute(cut)
        raw=sum(s*q for t,s,q in cut)/sum(q for t,s,q in cut)
        main,lo,rev=burst(cut,True),burst(cut,False),burst(w,True)
        parts.append((main,lo,rev,raw,len(hours[h])-len(cut)))
    def sign(x): return int(x>0)-int(x<0)
    def joint(a,b):
        x=[(r[0][0],r[b][a]) for r in parts if r[0][0] is not None and r[b][a] is not None]
        return dict(n=len(x),different=sum(sign(i)!=sign(j) for i,j in x))
    def desc(k):
        x=[r[k] for r in parts]
        return dict(covered=sum(v[0] is not None for v in x),volume_share_median=median(v[1] for v in x),
            signed_ratio_median=median(v[0] for v in x if v[0] is not None),qualifying_events=sum(v[2] for v in x))
    return dict(hours=len(parts),cut_discarded=sum(v[-1] for v in parts),source_sha256=pin,
                strict=desc(0),ties_as_adjacent_only=desc(1),reversed_tuples=desc(2),
                compare_equal_millis=joint(0,1),compare_reversed=joint(0,2),compare_hour_marginal=dict(n=sum(r[0][0] is not None for r in parts),
                         different=sum(sign(r[0][0])!=sign(r[3]) for r in parts if r[0][0] is not None)))

def run(out):
    check()
    results={d:analyze(Path("printclock_sources")/f"BTCUSDT-aggTrades-{d}.zip",p) for d,p in PINS.items()}
    m=dict(protocol=PROTOCOL,days=results,trained=False,
           implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(m,indent=2,sort_keys=True)+"\n")
    print(json.dumps(m,sort_keys=True))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    run(p.parse_args().out)
