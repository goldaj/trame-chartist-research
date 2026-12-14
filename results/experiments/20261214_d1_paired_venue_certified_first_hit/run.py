from itertools import accumulate
import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def load(ref,sha,key):
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()==sha
    with np.load(ref,allow_pickle=False) as g:
        t,y,prior,p=(g[z] for z in ("t","y","prior",key))
    assert np.all(np.diff(t)>0) and t[-1]<B(2022)
    return t,y.astype(bool),prior,p
def hit(w):
    for i,x in enumerate(accumulate(w),1):
        if abs(x)>=2:return i,1 if x>0 else -1
    return (0,0)
def sg(x):return (x>0)-(x<0)
def order(a,b,d=2):return -1 if a+d<b else 1 if b+d<a else 0
SPOT=("4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e","5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822","0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c","cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532","3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")
BIN=("0ebedd17183039d66b8a11bd85b0726b9cd7e0072a02f1ce69152ba6e98d7871","930aa36136ca5f814fcd16765feb637d6e56f16c080f32291a207d0ae66b6572","6a896c7a603a2c8deb12233e53c3f8fbc2676b8c0b7b85fcf53a3b57fad021d7","07ff8e3aa21d340a9e25c32644a4cd6c15e4280879d39815159eb5c858895488","cb4cf36e1590663a803b28261189a719fd00bc1d8eef672378df02a934862df2")
def grid(times,px,q):
    idx=np.minimum(np.searchsorted(times,q),len(times)-1)
    ok=np.all(times[idx]==q,axis=1)
    X=np.sign(np.diff(px[idx],axis=1)).astype(int)
    return X,ok
def encode(X,Y,ok):
    K=np.zeros((len(X),5),dtype=int)
    for i in np.flatnonzero(ok):
        a,b=hit(X[i]),hit(Y[i])
        if not (a[0] and b[0]):continue
        K[i,4]=int(a[1]!=b[1])+1
        z=order(a[0],b[0]);w=sg(a[0]-b[0])
        if z:
            p,q=(a,b) if z<0 else (b,a)
            K[i,0]=p[1];K[i,1]=q[1]
        if w:K[i,2]=(a if w<0 else b)[1]
        K[i,3]=int((a[1]+b[1])/2)
    return K
B12={
  "BTCUSDT-1h-2018-01.zip": "b649198039645124717f334443ae550d1060661ee03c5fb605cf067fab26dc85",
  "BTCUSDT-1h-2018-02.zip": "4e040b57a38af99b1f86efb12d95aed406b575af67b8038831523ff6362225d1",
  "BTCUSDT-1h-2018-03.zip": "a3f45f20d28eab88292d1baac72402ebf59f4462d0bb834288f69b59a65cbf5f",
  "BTCUSDT-1h-2018-04.zip": "d0fe439f2afab8677e423c9748bc96ef9694b8d60bf8a59790fd776d8ed18d87",
  "BTCUSDT-1h-2018-05.zip": "a365154fb49c29060df5f5b6a79181e4e667ca1bac049df26a067faa634ffa62",
  "BTCUSDT-1h-2018-06.zip": "20894cb34d1049cbdd93df83be5f218c6ae1b5ca27b689b1b076ac5bc809fb81",
  "BTCUSDT-1h-2018-07.zip": "29610f0bb84011e494b83881584d1eb2d3a61c5801ee51ebea7c1c4e6a9b4210",
  "BTCUSDT-1h-2018-08.zip": "cad3b2b11aefa082a07ae3d8f11dfd6ee5018702dfd3986277151b66ae002991",
  "BTCUSDT-1h-2018-09.zip": "d8109c9f64af195fb9babf498f84ece9e7ac471618977202dcf710461e124d00",
  "BTCUSDT-1h-2018-10.zip": "959094f6d37e7cae75951cea30fdc3d5b1eb9de58a6cf1ce40f0e49d0adfb79b",
  "BTCUSDT-1h-2018-11.zip": "a75aba58d80b798809e47819990fad71418c0982be1c4643b5a0490e0f86bd91",
  "BTCUSDT-1h-2018-12.zip": "c5f05f2966529220add51dc1ee66ab7408ae787179f96c288e4f6ff021f51edd",
  "BTCUSDT-1h-2019-01.zip": "41cb84ccff03d5372f22e7502a1c563dd7b3b15347fe086b16daa98aced7a179",
  "BTCUSDT-1h-2019-02.zip": "fc054507a0f33b54bcc2f292243b8caa765927572e92731283f42498c64dc4e6",
  "BTCUSDT-1h-2019-03.zip": "2c4a969908c2570299052b4faf27b4a39561b1043babc7a65a846a6a65abaa2e",
  "BTCUSDT-1h-2019-04.zip": "d37e1150e8f4556a22cb2ed98d9b6eefe7b5df3be9f06587e273baea2bbf960e",
  "BTCUSDT-1h-2019-05.zip": "ddffd71adc100760d31ab5ea0fb8d8ccf5f3c80a06a31808a024324b4a693799",
  "BTCUSDT-1h-2019-06.zip": "079b0071aaf0642d3608bca3ee14e50e394550176da3e4029d22761e288466e8",
  "BTCUSDT-1h-2019-07.zip": "f45beec30a4812d42b8eb3a34da3f75e5dee0433032a06ba57ff48644ee7c2f9",
  "BTCUSDT-1h-2019-08.zip": "50b058b5774190b577f1bc45767aeb33f4e947dc00e8d143f6c4afa0f5a3cd34",
  "BTCUSDT-1h-2019-09.zip": "2aaaf6e4d0455b889225ca1cfde23a15e2359850f803bc9998df30ac1bbef63f",
  "BTCUSDT-1h-2019-10.zip": "d44a2b3e463683c8bfc61c2f15f156665dc3dd3835e69c2ea3b49a518ca14b43",
  "BTCUSDT-1h-2019-11.zip": "63572600e87350f1d5679049a44e8338cf7b692d0c67220dc316267a91af108b",
  "BTCUSDT-1h-2019-12.zip": "87267b84d9f0e64ec94799d62de6730825c6a44f154ada5ed8c2dd267df78481",
  "BTCUSDT-1h-2020-01.zip": "4ef7fa698b6821493f4c8317bc616d48bcdf5951d32fe6e40aaa7608886e51ca",
  "BTCUSDT-1h-2020-02.zip": "0189065a1b789825448530cb3fdddcefa45ca13b0a6bca181f358c72d3a6d5e6",
  "BTCUSDT-1h-2020-03.zip": "cc36c481c31ef93115d96b5a7045ec2ef737e5339546d6688cb1f677526c6787",
  "BTCUSDT-1h-2020-04.zip": "4f08d13c81cadf8d5fc7afcd0924d084d2f81c7d004323812e7508ad135f89e7",
  "BTCUSDT-1h-2020-05.zip": "1559b30329851938a54e6782cd28dcbf34ec27a6cc82132250db9a357f4eaf5a",
  "BTCUSDT-1h-2020-06.zip": "2ccf45a7307e09dec1fd3622d54057e7e44371bf70a8be1030687f654341799e",
  "BTCUSDT-1h-2020-07.zip": "378b83c163c8d315075189b039b027d705c3ae225461f04c1226569a4edfcb99",
  "BTCUSDT-1h-2020-08.zip": "3b4fbdfe798389a1317e333772f176bce711856d87e68c1b77f09631b0cf4b84",
  "BTCUSDT-1h-2020-09.zip": "46f236c7cd38d72d4a37e80a45e357e7bec48bc89cc6a36c0c17ceb92ce8d101",
  "BTCUSDT-1h-2020-10.zip": "72fe011922ace0851a44ffa51327d75545212a7e8179867d514a5934ce93a6e0",
  "BTCUSDT-1h-2020-11.zip": "c3f3548fd082f0fa63d2138a5aca3b572729f6351de8a20c895a80acd3ae395b",
  "BTCUSDT-1h-2020-12.zip": "c880c8e76e2dbcbed04bc1ddd549949a94a4314520dc1f1becbd881453aa5ede",
  "BTCUSDT-1h-2021-01.zip": "a2fa12bec12d942e58dbc7fb223973bd2173dfccf8e09edc501bda40b3c3638e",
  "BTCUSDT-1h-2021-02.zip": "8cd20f5058dc7585cfa874a3ab0e5fd0096f369c182d8fda80dc16495050e018",
  "BTCUSDT-1h-2021-03.zip": "748783e9715835dd334fbc0cbbff0518962ebbcbe0430acb65f2f506193bad2d",
  "BTCUSDT-1h-2021-04.zip": "e5a33803814e6771c4c85e8f2e28e90e46d40f14ca3180a8c10c305cf07fab74",
  "BTCUSDT-1h-2021-05.zip": "728503d417904afff17b403e66f74c18ed0067d3f8e4215130c8a97180c9fccc",
  "BTCUSDT-1h-2021-06.zip": "9ea9585cf2c938044d2d1b613f451ff9482bd7d2a38da2c9d22cf0c9f00f65ac",
  "BTCUSDT-1h-2021-07.zip": "993a88728e31b4c4e6f3b28442ab251de5ee434fe06865e1b57063a4f91fc8d9",
  "BTCUSDT-1h-2021-08.zip": "5cadb462255761842326a2c4b5fe2a91c8a2135c3ba6dd5f0969877f0722f4be",
  "BTCUSDT-1h-2021-09.zip": "0d344f8ab39d910c148b89fada91256afcb3e8b20eb812ebc158ac8ac527ea07",
  "BTCUSDT-1h-2021-10.zip": "8065fe2ddd9992398b49fb76e83a60e51392e1ecd4b46c438c075d3e5f6e2291",
  "BTCUSDT-1h-2021-11.zip": "64d376e949c3518c3b526cac41322114a2e7287395e9089f0da34e25079c2940",
  "BTCUSDT-1h-2021-12.zip": "b01133a69b22aa7904742a06a892ff3811152377f61e23977051a937afe2fbaa"
}
def main(ref,p0,p1):
    import pandas as pd
    t,y,prior,p=load(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383","additive")
    use=t>=B(2018)
    t,y,prior,p=[a[use] for a in (t,y,prior,p)]
    assert (t%86400==0).all()
    ST=[];SV=[];BT=[];BV=[]
    for year,sha1 in zip(range(2018,2022),SPOT[1:]):
        src=Path(p0)/f"BTCUSD_bitstamp_1min_{year}.csv.gz"
        assert hashlib.sha256(src.read_bytes()).hexdigest()==sha1
        s=pd.read_csv(src,usecols=["datetime_utc","close"])
        st=pd.to_datetime(s.datetime_utc,utc=True).astype('int64').to_numpy()//10**9+60
        ST.append(st);SV.append(s.close.to_numpy())
        for m in range(1,13):
            bs=Path(p1)/f"BTCUSDT-1h-{year}-{m:02}.zip"
            assert hashlib.sha256(bs.read_bytes()).hexdigest()==B12[bs.name]
            b=pd.read_csv(bs,header=None,usecols=[0,4,6])
            op=b[0].to_numpy(dtype=np.int64);ct=b[6].to_numpy(dtype=np.int64)+1
            good=(ct-op==3600000)&(ct%3600000==0)
            BT.append(ct[good]//1000);BV.append(b[4].to_numpy()[good])
    st,sv,bt,bv=map(np.concatenate,(ST,SV,BT,BV))
    assert np.all(np.diff(st)>0) and np.all(np.diff(bt)>0)
    origin=t-86400
    q=origin[:,None]-21600-np.arange(6,-1,-1)*10800
    X,x=grid(st,sv,q);Y,z=grid(bt,bv,q)
    ok=x&z; F=encode(X,Y,ok)
    for k in (6,len(F)//2,len(F)-1):
        a=st<=origin[k]-21600;c=bt<=origin[k]-21600
        x0,x1=grid(st[a],sv[a],q[:k+1])
        z0,z1=grid(bt[c],bv[c],q[:k+1])
        assert np.array_equal(encode(x0,z0,x1&z1),F[:k+1])
    M=t>=B(2021);A=~M;base=p>prior
    def score(y,q):return (q[y].mean()+(~q[~y]).mean())/2
    ym=y[M];bm=base[M];n=len(ym);assert n==365
    rng=np.random.default_rng(911);b=7
    i=(rng.integers(0,n,size=(1000,(n+b-1)//b,1))+np.arange(b)).reshape(1000,-1)[:,:n]%n
    w=ym[i];w0=np.sum(~w,axis=1);w1=np.sum(w,axis=1)
    out=dict(n=n,train_n=int(A.sum()),eligible_train=int(ok[A].sum()),eligible_monitor=int(ok[M].sum()),
             both=int(np.count_nonzero(F[M,4])),both_disagree=int((F[M,4]==2).sum()),
             lead_vs_lag_distinct=int(((F[M,0]!=0)&(F[M,0]!=F[M,1])).sum()),baseline=score(ym,bm),arms={})
    for j,name in enumerate(("certified_lead","same_dates_laggard","nominal_lead","paired_sign_agreement")):
        e=F[:,j]
        nz=e[A][e[A]!=0];anchor=int(nz[0]) if len(nz) else 1
        coeff=min([0,-.01,.01,-.02,.02],key=lambda a:(-score(y[A],(p+a*e>prior)[A]),abs(a),a*anchor))
        q=(p+coeff*e>prior)[M]
        delta=q[i].astype(int)-bm[i].astype(int)
        dd=.5*((delta*w).sum(axis=1)/w1-(delta*~w).sum(axis=1)/w0)
        out["arms"][name]=dict(coeff=coeff,accuracy=score(ym,q),signal_nonzero=int(np.count_nonzero(e[M])),repairs=int(((q==ym)&(bm!=ym)).sum()),new_errors=int(((q!=ym)&(bm==ym)).sum()),interval=[float(z) for z in np.quantile(dd,[.05,.95])])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
