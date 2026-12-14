from h1_reentry_content_at_equal_mask import load
from pathlib import Path
from datetime import datetime,timezone
from math import log
import sys,json,hashlib
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
import csv,zipfile,io
PINS={"PAXGUSDT-1h-2021-01.zip":"9d9462fc31d39c3c37bfee5f2ab75ebca2c8df8b5fb606de41907e6e1a9ed6c9","PAXGUSDT-1h-2021-02.zip":"224ee3cc6e41918ed4dec3620f7b1ba6f09019f35fa5c35771493cffd5226aee","PAXGUSDT-1h-2021-03.zip":"f43b03b27efa870787a602c199ddd96f0acf79b8d95a22dfcd279a4beb593068","PAXGUSDT-1h-2021-04.zip":"edc247ee04c71a8fc882933f2e8fe893d1779ee13a4a942c4ffbde7df99fb74e","PAXGUSDT-1h-2021-05.zip":"4936aac26f2eef65362ff6869572e45eb68da5f473538f489bc8e639cf1b9d28","PAXGUSDT-1h-2021-06.zip":"89da355972c3e924c2b10d05fba974d526d2fdfcd3351f79847a64eb07ac5184","PAXGUSDT-1h-2021-07.zip":"ddfb07d32e78b23550c0937dcdc3f10555ef8aec75645d24f593d49fe2e74489","PAXGUSDT-1h-2021-08.zip":"6049f6e8020479b2f1937b60e6300ff60d0bb2f0faa9df32bf2fffb6d977b81e","PAXGUSDT-1h-2021-09.zip":"5da61a93e0714e4a459a0cd5c638a974ecb0c611f90cca27245820bb5ff6731a","PAXGUSDT-1h-2021-10.zip":"7fa3da87cf22e5d3d1d147a7a7707776c86a62d917cee054c9034f6d46495764","PAXGUSDT-1h-2021-11.zip":"709e004a831d36f67a624b11b99a9e2b63de9c31bb6797fa93fbaf08e05e011f","PAXGUSDT-1h-2021-12.zip":"ef793b66b2ec4b1571295d10842783db186714f3366b4d9b42595930bd288106"}
def verify(p,s):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
def gold(path):
    G={}
    for name,h in sorted(PINS.items()):
        p=path/name
        assert hashlib.sha256(p.read_bytes()).hexdigest()==h
        mo=int(name[-6:-4]);beg=B(2021,mo);end=B(2021,mo+1) if mo<12 else B(2022)
        with zipfile.ZipFile(p) as z, io.TextIOWrapper(z.open(name.removesuffix('.zip')+'.csv')) as f:
            for r in csv.reader(f):
                t=int(r[0]);assert t%3600000==0 and beg<=t//1000<end
                if t//1000+3600>=B(2022):continue
                if int(r[6])!=t+3599999:continue
                k=t//3600000+1;assert k not in G
                G[k]=float(r[4]);assert G[k]>0
    return G
def ev(v):
    return int(v>=.001)-int(v<=-.001)
def run(bitstamp,paxg):
    t,P,c=load(bitstamp,2021)
    A={int(i+1):float(z) for i,z in zip(t,c)}
    B=gold(paxg);U=A.keys()&B.keys()
    E={k:(ev(log(A[k]/A[k-1])),ev(log(B[k]/B[k-1]))) for k in sorted(U) if k-1 in U}
    def tokenize(mode):
        confirmed={}
        last=state=invert=reply=0;prev=None
        for t,(a,b) in E.items():
            if prev is None or t-prev!=1:last=state=invert=reply=0
            prev=t
            if invert and (t-invert>4):invert=reply=state=0
            kinds=('A','B') if mode!='BA' else ('B','A')
            for k in kinds:
                if k=='A' and a:
                    if last*a<0:
                        invert=t;reply=0;state=a
                    elif invert and reply and a==state and (mode!='strict' or (reply<t and (not b or a==b))):
                        confirmed[t]=(a,invert,reply)
                        invert=reply=state=0
                    last=a
                elif k=='B' and b and invert:
                    if b!=state:reply=0
                    elif mode!='strict' or invert<t:reply=t
        return confirmed
    T={x:tokenize(x) for x in ('strict','AB','BA')}
    F=T['strict'];out={}
    for k,W in T.items():
        out[k]=dict(tokens=len(W),step_same_hour=sum(p==i or p==t for t,(_,i,p) in W.items()),same_strict_signature=sum(F.get(t)==z for t,z in W.items()),
                    strict_absent=len(F.keys()-W.keys()),not_in_strict=len(W.keys()-F.keys()))
    return dict(common_hours=len(E),joint_signal=sum(bool(a and b) for a,b in E.values()),modes=out,serialization_match=sum(T['AB'].get(t)==v for t,v in T['BA'].items()))
if __name__=='__main__':print(json.dumps(run(*map(Path,sys.argv[1:])),indent=2))
