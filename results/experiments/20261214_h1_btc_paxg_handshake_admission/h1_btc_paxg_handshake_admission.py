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
def masks(bitstamp,paxg):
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
    return E,T
import numpy as np
from collections import defaultdict
def run(bitstamp,paxg,pred):
    E,T=masks(bitstamp,paxg)
    assert [len(T[k]) for k in ('strict','AB','BA')]==[328,1042,979]
    assert hashlib.sha256(pred.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(pred,allow_pickle=False) as g:
        tt=g['t'];assert tt.max()<B(2022)
        lookup={int(t//3600)-1:i for i,t in enumerate(tt)}
        H=[t for t in E if t in lookup];J=[lookup[t] for t in H]
        yy=g['y'].astype(bool);cut0=g['cut']>g['prior'];cut=cut0[J];y=yy[J]
        NG=min(yy.sum(),(~yy).sum())
        baseG=float(.5*(cut0[yy].mean()+(~cut0[~yy]).mean()))
    wb=np.where(y,.5/y.sum(),.5/(~y).sum())
    bad=(cut!=y);base=float(wb[~bad].sum())
    pools=defaultdict(list)
    for i,t in enumerate(H):
        if E[t][0]:
            key=(datetime.fromtimestamp(t*3600,tz=timezone.utc).month,E[t][0])
            pools[key].append(i)
    rng=np.random.default_rng(20261214);out={}
    for m,W in T.items():
        z=np.array([t in W for t in H],bool)
        n=int(z.sum());assert all(E[t][0] for t in H if t in W)
        pp=[]
        for _ in range(100):
            I=[]
            for j in pools.values():
                k=int(z[j].sum())
                I.extend(rng.choice(j,k,replace=False))
            assert len(I)==n
            ii=np.asarray(I,dtype=int);pp.append(float(base+wb[ii][bad[ii]].sum()))
        out[m]=dict(activation=n,errors=int((z&bad).sum()),local_perfect=float(base+wb[z&bad].sum()),placebo_quantiles=np.quantile(pp,[.025,.5,.975]).tolist(),upper_global_coverage=float(baseG+n*.5/NG))
    return dict(n=len(H),CUT_local=base,CUT_global=baseG,arms=out)
if __name__=='__main__':print(json.dumps(run(*map(Path,sys.argv[1:])),indent=2))
