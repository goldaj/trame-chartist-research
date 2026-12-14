from pathlib import Path
import csv,gzip,zipfile,io,sys,json,hashlib
from collections import Counter
from decimal import Decimal
from datetime import datetime,timezone
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
PINS={"BTCUSDT-1h-2020-01.zip":"4ef7fa698b6821493f4c8317bc616d48bcdf5951d32fe6e40aaa7608886e51ca","BTCUSDT-1h-2020-02.zip":"0189065a1b789825448530cb3fdddcefa45ca13b0a6bca181f358c72d3a6d5e6","BTCUSDT-1h-2020-03.zip":"cc36c481c31ef93115d96b5a7045ec2ef737e5339546d6688cb1f677526c6787","BTCUSDT-1h-2020-04.zip":"4f08d13c81cadf8d5fc7afcd0924d084d2f81c7d004323812e7508ad135f89e7","BTCUSDT-1h-2020-05.zip":"1559b30329851938a54e6782cd28dcbf34ec27a6cc82132250db9a357f4eaf5a","BTCUSDT-1h-2020-06.zip":"2ccf45a7307e09dec1fd3622d54057e7e44371bf70a8be1030687f654341799e","BTCUSDT-1h-2020-07.zip":"378b83c163c8d315075189b039b027d705c3ae225461f04c1226569a4edfcb99","BTCUSDT-1h-2020-08.zip":"3b4fbdfe798389a1317e333772f176bce711856d87e68c1b77f09631b0cf4b84","BTCUSDT-1h-2020-09.zip":"46f236c7cd38d72d4a37e80a45e357e7bec48bc89cc6a36c0c17ceb92ce8d101","BTCUSDT-1h-2020-10.zip":"72fe011922ace0851a44ffa51327d75545212a7e8179867d514a5934ce93a6e0","BTCUSDT-1h-2020-11.zip":"c3f3548fd082f0fa63d2138a5aca3b572729f6351de8a20c895a80acd3ae395b","BTCUSDT-1h-2020-12.zip":"c880c8e76e2dbcbed04bc1ddd549949a94a4314520dc1f1becbd881453aa5ede","BTCUSDT-1h-2021-01.zip":"a2fa12bec12d942e58dbc7fb223973bd2173dfccf8e09edc501bda40b3c3638e","BTCUSDT-1h-2021-02.zip":"8cd20f5058dc7585cfa874a3ab0e5fd0096f369c182d8fda80dc16495050e018","BTCUSDT-1h-2021-03.zip":"748783e9715835dd334fbc0cbbff0518962ebbcbe0430acb65f2f506193bad2d","BTCUSDT-1h-2021-04.zip":"e5a33803814e6771c4c85e8f2e28e90e46d40f14ca3180a8c10c305cf07fab74","BTCUSDT-1h-2021-05.zip":"728503d417904afff17b403e66f74c18ed0067d3f8e4215130c8a97180c9fccc","BTCUSDT-1h-2021-06.zip":"9ea9585cf2c938044d2d1b613f451ff9482bd7d2a38da2c9d22cf0c9f00f65ac","BTCUSDT-1h-2021-07.zip":"993a88728e31b4c4e6f3b28442ab251de5ee434fe06865e1b57063a4f91fc8d9","BTCUSDT-1h-2021-08.zip":"5cadb462255761842326a2c4b5fe2a91c8a2135c3ba6dd5f0969877f0722f4be","BTCUSDT-1h-2021-09.zip":"0d344f8ab39d910c148b89fada91256afcb3e8b20eb812ebc158ac8ac527ea07","BTCUSDT-1h-2021-10.zip":"8065fe2ddd9992398b49fb76e83a60e51392e1ecd4b46c438c075d3e5f6e2291","BTCUSDT-1h-2021-11.zip":"64d376e949c3518c3b526cac41322114a2e7287395e9089f0da34e25079c2940","BTCUSDT-1h-2021-12.zip":"b01133a69b22aa7904742a06a892ff3811152377f61e23977051a937afe2fbaa","USDCUSDT-1h-2020-01.zip":"90ef81c8720e33bf569e0e1ea13c5845503555814e8c22d1f67b35dd773dbc46","USDCUSDT-1h-2020-02.zip":"08378317d7586dff420b128f3f2e21284f8ac7c0f38b10ddb7eab3024b0a254a","USDCUSDT-1h-2020-03.zip":"31aad0eb04dc26dabf90616d5e56d0f32ad0a036977b49b5dba696ec67b0f1d0","USDCUSDT-1h-2020-04.zip":"0cba52729a1a825152fb29c42f2bd545eb9ac80218005160bfcefc8a502e6429","USDCUSDT-1h-2020-05.zip":"edc306fffbffaf1e93b9470bc96eada5c664d1c099f60e06320b6e15284bc31e","USDCUSDT-1h-2020-06.zip":"159a6cc267ff12621461ea030d12a5c7a8b763853e0897829003da04c168b1c7","USDCUSDT-1h-2020-07.zip":"65cea6fec7ae35d06b32be0a967eb90f1c78f6cf02baf244084fd0d1769315cb","USDCUSDT-1h-2020-08.zip":"1d54d9879155b40d9387acbbcc4d52da91f5ec80795798713d58b13d78fc5164","USDCUSDT-1h-2020-09.zip":"424cc3377118dda9c64c7eb4413f65b741de812479a1582090c9f73a717eb257","USDCUSDT-1h-2020-10.zip":"c7bafde680309d69d5d4802b471308126802c6be81b15e0733ded3d12db667f5","USDCUSDT-1h-2020-11.zip":"5f219a1ed0cb1f55be1c03a03d348dfc07da5a532aa3c5a6e92ea3cec609d1f4","USDCUSDT-1h-2020-12.zip":"f113303c3e8d4defeb5715bc2211ed50cabfde1ee9cda8c5bd195151d46cc180","USDCUSDT-1h-2021-01.zip":"0107689c75de1654e8033bd10865d503f20c5d98aeb59e7bf730726f9b8bf7b5","USDCUSDT-1h-2021-02.zip":"79c42177cf9c5bc8bba7bfc5a03eec60683a0f4d2df22438f24dcf89aa2c8491","USDCUSDT-1h-2021-03.zip":"93dade67b43a00b421bbfdc3d7e88ade11f0018622fea708e56b994709d24d4a","USDCUSDT-1h-2021-04.zip":"90319fcb29e82e7b1ee1723e4f866fd2aab929c422165cec1246893beb59e099","USDCUSDT-1h-2021-05.zip":"12a38c95fcfc1a22904d9dd6ae85b446ac94409cd116c136c30016062f3dd159","USDCUSDT-1h-2021-06.zip":"9b812b8ff0faf3b62e22f3c457ad3ef3eda52941e783230b8ddeef5b8842c934","USDCUSDT-1h-2021-07.zip":"7e8d9dedbe366a89948514f376227d51e4261dfc89af50407ddbdb9eeca4ac2b","USDCUSDT-1h-2021-08.zip":"aa6cde12ecfdc5d7fcd9f552c9c6d75df10f19ced969b47844fd9dc7babd3842","USDCUSDT-1h-2021-09.zip":"69d44bed4f81740b10c625ed2423d22839c2aaefed2a98d53f78d4369ebdff85","USDCUSDT-1h-2021-10.zip":"76c76a3ffefc0f1b6f12b0fc96ef418819cdfbd0a41552d7fb2cc399971a2493","USDCUSDT-1h-2021-11.zip":"78fc31103a239a805e12131428cc4f1d48eb0bd4e0478908487c4bb0d7eb3ff0","USDCUSDT-1h-2021-12.zip":"01a9f538cddc63f43b75dd196cdfc6890bc4380daa3c88fd943b58b607ead167"}
def verify(p,s):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
def grid_stamp(p, year):
    verify(p,{2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}[year])
    T={};a=[];prev=B(year)-60
    with gzip.open(p,"rt") as f:
        for r in csv.DictReader(f):
            t=int(datetime.fromisoformat(r["datetime_utc"]).timestamp())
            assert B(year)<=t<B(year+1) and t%60==0 and t>prev;prev=t
            if t%3600==0:a=[]
            a.append((t,r["close"]))
            if t%3600==3540 and len(a)==60 and a[0][0]==t-3540:T[t+60]=Decimal(a[-1][1])
    return T
def grid_zips(path,ticker):
    T={};bad=0;prev=0
    for name,h in sorted(PINS.items()):
        if not name.startswith(ticker+"-"):continue
        p=Path(path)/name;verify(p,h);m=int(name[-6:-4]);year=int(name[-11:-7]);lo=B(year,m);hi=B(year,m+1) if m<12 else B(year+1)
        with zipfile.ZipFile(p) as z, io.TextIOWrapper(z.open(name.removesuffix(".zip")+".csv")) as f:
            for r in csv.reader(f):
                t=int(r[0]);assert t%3600000==0 and lo<=t//1000<hi and t>prev;prev=t
                if int(r[6])!=t+3599999:bad+=1;continue
                T[t//1000+3600]=Decimal(r[4])
    return T,bad
from itertools import product
PINS={k:v for k,v in PINS.items() if k.startswith("BTCUSDT-")}

def symbols(row):
    x=row[0]
    assert x>0 and min(row)>0
    return [2 if 10000*(v-x)>=15*x else -2 if 10000*(v-x)<=-15*x else 0 if 10000*abs(v-x)<=5*x else 1 for v in row[1:]]

def parse(s):
    d=0
    for i,k in enumerate(s,1):
        if not d and abs(k)==2:d=k//2
        elif d and k==0:return (i,d)
    return (0,0)

def main(stamp20,stamp21,btc,ref):
    assert symbols(list(map(Decimal,[10000,10015,10006,9986,9995])))==[2,1,1,0]
    assert parse((2,0,-2,0))==(2,1)
    assert parse((0,0,-2,0))==(4,-1)
    verify(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    M=grid_stamp(stamp20,2020)|grid_stamp(stamp21,2021);Q,qbad=grid_zips(btc,"BTCUSDT")
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2020))&(g["t"]<B(2022));t,y,p,q=(g[k][use] for k in ("t","y","prior","additive"))
    assert len(t)==731 and len(set(t))==731 and (t%86400==0).all()
    y=y.astype(bool);pred=q>p;err=y!=pred;refba=float((pred[y].mean()+(~pred[~y]).mean())/2);den=[int(sum(y==c)) for c in (0,1)]
    count=Counter(); repaired=[0,0]
    for i,o in enumerate(t-86400):
        u=[int(o)-21600*j for j in (4,3,2,1,0)]
        if any(z not in M or z not in Q for z in u):continue
        a,b=[symbols([v[z] for z in u]) for v in (M,Q)]
        S={parse(a),parse(b)}
        L={parse(x) for x in product(*(sorted({x,y}) for x,y in zip(a,b)))}
        assert S<=L
        count["eligible"]+=1
        count["paths_disagree"]+=len(S)>1
        count["same_support_expanded"]+=len(S)<len(L)
        count["new_absence"]+=(0,0) in L-S
        count["new_success_at_origin"]+=any(k[0]==4 for k in L-S)
        count["new_sign_at_origin"]+=any(k[0]==4 for k in L-S) and any(k[0]==4 for k in S)
        for key,z in (("coherent",S),("mixed",L)):
            count[key+"_certain_origin"]+=len(z)==1 and next(iter(z))[0]==4
        if len(S)==1 and next(iter(S))[0]==4 and len(L)>1:
            count["gained_certain_origin"]+=1
            if err[i]:repaired[int(y[i])]+=1
    print(json.dumps(dict(n=len(y),count=count,bad_close=qbad,reference=refba,errors_by_class=repaired,ceiling=refba+sum(repaired[k]/(2*den[k]) for k in (0,1))),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
