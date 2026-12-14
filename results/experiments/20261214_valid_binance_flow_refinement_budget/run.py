from pathlib import Path
import csv,gzip,zipfile,io,sys,json,hashlib
from collections import Counter
from decimal import Decimal
from datetime import datetime,timezone
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
PINS={"BTCUSDT-1h-2021-01.zip":"a2fa12bec12d942e58dbc7fb223973bd2173dfccf8e09edc501bda40b3c3638e","BTCUSDT-1h-2021-02.zip":"8cd20f5058dc7585cfa874a3ab0e5fd0096f369c182d8fda80dc16495050e018","BTCUSDT-1h-2021-03.zip":"748783e9715835dd334fbc0cbbff0518962ebbcbe0430acb65f2f506193bad2d","BTCUSDT-1h-2021-04.zip":"e5a33803814e6771c4c85e8f2e28e90e46d40f14ca3180a8c10c305cf07fab74","BTCUSDT-1h-2021-05.zip":"728503d417904afff17b403e66f74c18ed0067d3f8e4215130c8a97180c9fccc","BTCUSDT-1h-2021-06.zip":"9ea9585cf2c938044d2d1b613f451ff9482bd7d2a38da2c9d22cf0c9f00f65ac","BTCUSDT-1h-2021-07.zip":"993a88728e31b4c4e6f3b28442ab251de5ee434fe06865e1b57063a4f91fc8d9","BTCUSDT-1h-2021-08.zip":"5cadb462255761842326a2c4b5fe2a91c8a2135c3ba6dd5f0969877f0722f4be","BTCUSDT-1h-2021-09.zip":"0d344f8ab39d910c148b89fada91256afcb3e8b20eb812ebc158ac8ac527ea07","BTCUSDT-1h-2021-10.zip":"8065fe2ddd9992398b49fb76e83a60e51392e1ecd4b46c438c075d3e5f6e2291","BTCUSDT-1h-2021-11.zip":"64d376e949c3518c3b526cac41322114a2e7287395e9089f0da34e25079c2940","BTCUSDT-1h-2021-12.zip":"b01133a69b22aa7904742a06a892ff3811152377f61e23977051a937afe2fbaa","ETHUSDT-1h-2021-01.zip":"01d6bb8175fb847a256ca1cc14dce06194a86c740d7edc951a5d2835aba9b577","ETHUSDT-1h-2021-02.zip":"f2e871ec862f36045bfa06a05210832d6b772a101a62b18bc7acddf906083b44","ETHUSDT-1h-2021-03.zip":"64d15bc69f1788ccfa775cea47bf2f614a2ccb4eccf66257f512c8cd99d497ad","ETHUSDT-1h-2021-04.zip":"299b928009158743a92860a66c75ba898243ecbdfa8ef9b346c0a7fd553bcbff","ETHUSDT-1h-2021-05.zip":"56707e7dbceacc194a6ecd31ea2b2a75a5c5f428182e63055217188c7e47c89d","ETHUSDT-1h-2021-06.zip":"e5244f5f095543d47d24a617c67292cf5daf95cc403407f5fff2fbd394580512","ETHUSDT-1h-2021-08.zip":"9e390848fe76625e72b8f4eac86d405ed33c79ca9d79d9af14266c54d9d215af","ETHUSDT-1h-2021-09.zip":"c10a61248a5c92280e35beadcfdf33220fdc0561ab1973893a4fe5a3335d3b78","ETHUSDT-1h-2021-10.zip":"332cdaac0de88dd2452c0ed2561f86e99ebba6f89d9db69b35aa9f52acafe805","ETHUSDT-1h-2021-11.zip":"fc8093a34678bd6ce4436c411127a69f245b2d5cfa6208aee67ffda504a70664","ETHUSDT-1h-2021-12.zip":"7cec67435b94112e7d1a8ec45b4d0167735102d12cb8649699aedf5018b09a80","ETHUSDT-1h-2021-07.zip":"7048eb9eec2a091a3550f16870b93165eb21885ba6e217dac28682aebf248241"}
def verify(p,s):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
def grid_zips(path,ticker):
    T={};bad=0;prev=0
    for name,h in sorted(PINS.items()):
        if not name.startswith(ticker+"-"):continue
        p=Path(path)/name;verify(p,h);m=int(name[-6:-4]);lo=B(2021,m);hi=B(2021,m+1) if m<12 else B(2022)
        with zipfile.ZipFile(p) as z, io.TextIOWrapper(z.open(name.removesuffix(".zip")+".csv")) as f:
            for r in csv.reader(f):
                t=int(r[0]);assert t%3600000==0 and lo<=t//1000<hi and t>prev;prev=t
                if int(r[6])!=t+3599999:bad+=1;continue
                v,w=Decimal(r[5]),Decimal(r[9]);assert 0<=w<=v
                T[t//1000+3600]=(w,v-w)
    return T,bad
def sgn(a,b):return int(a>b)-int(a<b)

def results(w):
    b=s=c=u=0
    for x,y in w:
        c+=b*y-s*x;u+=x*y;b+=x;s+=y
    g=u-abs(c)
    def cost(a):
        if g<0:return 0
        v=0
        for i,k in enumerate(a,1):
            v+=k
            if 2*v>g:return i
        return len(w)+1
    mass=sorted((x*y for x,y in w),reverse=True)
    total=[x*y for x,y in sorted(w,key=lambda q:q[0]+q[1],reverse=True)]
    rec=[x*y for x,y in w[::-1]]
    a,b,d=cost(mass),cost(total),cost(rec)
    assert a<=b and a<=d
    return a,b,d
def main(data):
    Q,bad=grid_zips(data,"BTCUSDT")
    out={}
    for h,k in ((3600,4),(86400,24)):
        n=0;c=Counter();hist=[Counter() for _ in range(3)]
        for t in range(B(2021),B(2022),h):
            end=t-h-3600;keys=range(end-(k-1)*3600,end+3600,3600)
            if not all(q in Q for q in keys):continue
            n+=1
            r=results([Q[q] for q in keys])
            for i,v in enumerate(r):hist[i][v]+=1
            c["volume_needs_more"]+=r[1]>r[0]
            c["recency_needs_more"]+=r[2]>r[0]
        out[h]=dict(n=n,noncanonical=bad,order=("mixed_product","total_volume","recency"),hist=hist,counts=c)
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
