from pathlib import Path
import csv,gzip,zipfile,io,sys,json,hashlib
from collections import Counter
from decimal import Decimal
from datetime import datetime,timezone
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
PINS={"BTCUSDT-1h-2021-01.zip":"a2fa12bec12d942e58dbc7fb223973bd2173dfccf8e09edc501bda40b3c3638e","BTCUSDT-1h-2021-02.zip":"8cd20f5058dc7585cfa874a3ab0e5fd0096f369c182d8fda80dc16495050e018","BTCUSDT-1h-2021-03.zip":"748783e9715835dd334fbc0cbbff0518962ebbcbe0430acb65f2f506193bad2d","BTCUSDT-1h-2021-04.zip":"e5a33803814e6771c4c85e8f2e28e90e46d40f14ca3180a8c10c305cf07fab74","BTCUSDT-1h-2021-05.zip":"728503d417904afff17b403e66f74c18ed0067d3f8e4215130c8a97180c9fccc","BTCUSDT-1h-2021-06.zip":"9ea9585cf2c938044d2d1b613f451ff9482bd7d2a38da2c9d22cf0c9f00f65ac","BTCUSDT-1h-2021-07.zip":"993a88728e31b4c4e6f3b28442ab251de5ee434fe06865e1b57063a4f91fc8d9","BTCUSDT-1h-2021-08.zip":"5cadb462255761842326a2c4b5fe2a91c8a2135c3ba6dd5f0969877f0722f4be","BTCUSDT-1h-2021-09.zip":"0d344f8ab39d910c148b89fada91256afcb3e8b20eb812ebc158ac8ac527ea07","BTCUSDT-1h-2021-10.zip":"8065fe2ddd9992398b49fb76e83a60e51392e1ecd4b46c438c075d3e5f6e2291","BTCUSDT-1h-2021-11.zip":"64d376e949c3518c3b526cac41322114a2e7287395e9089f0da34e25079c2940","BTCUSDT-1h-2021-12.zip":"b01133a69b22aa7904742a06a892ff3811152377f61e23977051a937afe2fbaa","USDCUSDT-1h-2021-01.zip":"0107689c75de1654e8033bd10865d503f20c5d98aeb59e7bf730726f9b8bf7b5","USDCUSDT-1h-2021-02.zip":"79c42177cf9c5bc8bba7bfc5a03eec60683a0f4d2df22438f24dcf89aa2c8491","USDCUSDT-1h-2021-03.zip":"93dade67b43a00b421bbfdc3d7e88ade11f0018622fea708e56b994709d24d4a","USDCUSDT-1h-2021-04.zip":"90319fcb29e82e7b1ee1723e4f866fd2aab929c422165cec1246893beb59e099","USDCUSDT-1h-2021-05.zip":"12a38c95fcfc1a22904d9dd6ae85b446ac94409cd116c136c30016062f3dd159","USDCUSDT-1h-2021-06.zip":"9b812b8ff0faf3b62e22f3c457ad3ef3eda52941e783230b8ddeef5b8842c934","USDCUSDT-1h-2021-07.zip":"7e8d9dedbe366a89948514f376227d51e4261dfc89af50407ddbdb9eeca4ac2b","USDCUSDT-1h-2021-08.zip":"aa6cde12ecfdc5d7fcd9f552c9c6d75df10f19ced969b47844fd9dc7babd3842","USDCUSDT-1h-2021-09.zip":"69d44bed4f81740b10c625ed2423d22839c2aaefed2a98d53f78d4369ebdff85","USDCUSDT-1h-2021-10.zip":"76c76a3ffefc0f1b6f12b0fc96ef418819cdfbd0a41552d7fb2cc399971a2493","USDCUSDT-1h-2021-11.zip":"78fc31103a239a805e12131428cc4f1d48eb0bd4e0478908487c4bb0d7eb3ff0","USDCUSDT-1h-2021-12.zip":"01a9f538cddc63f43b75dd196cdfc6890bc4380daa3c88fd943b58b607ead167"}
def verify(p,s):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
def grid_stamp(p):
    verify(p,"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")
    T={};a=[];prev=B(2021)-60
    with gzip.open(p,"rt") as f:
        for r in csv.DictReader(f):
            t=int(datetime.fromisoformat(r["datetime_utc"]).timestamp())
            assert B(2021)<=t<B(2022) and t%60==0 and t>prev;prev=t
            if t%3600==0:a=[]
            a.append((t,r["close"]))
            if t%3600==3540 and len(a)==60 and a[0][0]==t-3540:T[t+60]=Decimal(a[-1][1])
    return T
def grid_zips(path,ticker):
    T={};bad=0;prev=0
    for name,h in sorted(PINS.items()):
        if not name.startswith(ticker+"-"):continue
        p=Path(path)/name;verify(p,h);m=int(name[-6:-4]);lo=B(2021,m);hi=B(2021,m+1) if m<12 else B(2022)
        with zipfile.ZipFile(p) as z, io.TextIOWrapper(z.open(name.removesuffix(".zip")+".csv")) as f:
            for r in csv.reader(f):
                t=int(r[0]);assert t%3600000==0 and lo<=t//1000<hi and t>prev;prev=t
                if int(r[6])!=t+3599999:bad+=1;continue
                T[t//1000+3600]=Decimal(r[4])
    return T,bad
def sgn(a,b):return int(a>b)-int(a<b)
def main(stamp,btc,peg,ref):
    verify(ref,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546")
    M=grid_stamp(stamp);Q,qbad=grid_zips(btc,"BTCUSDT");S,sbad=grid_zips(peg,"USDCUSDT")
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2021))&(g["t"]<B(2022));t,y,p,q=(g[k][use] for k in ("t","y","prior","cut"))
    assert len(t)==8760
    y=y.astype(bool);pred=q>p;err=y!=pred;refba=float((pred[y].mean()+(~pred[~y]).mean())/2);den=[int(sum(y==c)) for c in (0,1)]
    idx=[];F=[[],[]];O=[Counter(),Counter()];signs=[Counter() for _ in range(4)]
    for i,origin in enumerate(t-3600):
        x=int(origin);v=x-3600;w=v-3600
        if not (x in M and v in M and x in Q and v in Q and x in S and v in S and w in S):continue
        b=sgn(M[x],M[v]);z=sgn(Q[x],Q[v])
        a=sgn(Q[x]*S[v],Q[v]*S[x]);c=sgn(Q[x]*S[w],Q[v]*S[v])
        idx.append(i)
        for k,r in enumerate((b,z,a,c)):signs[k][r]+=1
        for k,r in enumerate((a,c)):
            F[k].append(r!=z)
            O[k]["corrected_disagreement"]+=int(z!=b and r==b)
            O[k]["introduced_disagreement"]+=int(z==b and r!=b)
            O[k]["still_disagree_after_sign_change"]+=int(z!=b and r!=b and z!=r)
    idx=np.array(idx);F=np.array(F,dtype=bool);assert len(idx)>8000
    out=dict(n=len(y),eligible=len(idx),bad_close=[qbad,sbad],baseline=refba,signs=signs,intersect=int((F[0]&F[1]).sum()),arms=[])
    for k,g in enumerate(F):
        e=idx[g];h=[int(sum(err[e]&(y[e]==c))) for c in (0,1)]
        out["arms"].append(dict(shifted=len(e),errors_by_class=h,**O[k],ceiling=refba+sum(h[c]/(2*den[c]) for c in (0,1))))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
