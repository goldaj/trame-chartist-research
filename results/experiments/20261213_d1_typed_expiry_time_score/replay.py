from pathlib import Path
import csv,gzip,zipfile,io,sys,json,hashlib,math
from collections import Counter
from datetime import datetime,timezone
import numpy as np
B=lambda y,m=1:int(datetime(y,m,1,tzinfo=timezone.utc).timestamp())
def verify(p,s):assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==s
def cls(o,c):
    x=math.log(c/o)
    return 0 if abs(x)<.001 else (1 if x>0 else -1)*(1 if abs(x)>=.003 else 2)
def aggregate(rows,lo,hi):
    a=[];d={};prev=lo-60
    for t,o,c in rows:
        assert lo<=t<hi and t%60==0 and t>prev;prev=t
        if t%3600==0:a=[]
        a.append((t,o,c))
        if t%3600==3540 and len(a)==60 and a[0][0]==t-3540:d[t+60]=cls(a[0][1],c)
    return d
def one(A,B,t,strict):
    edges=[]
    for u,x in A:
        if u+abs(x)>t:continue
        edges.append([i for i,(v,y) in enumerate(B) if x*y>0 and abs(u-v)<=(min(abs(x),abs(y)) if strict else 2)])
    match={}
    def add(i,seen):
        for j in edges[i]:
            if j in seen:continue
            seen.add(j)
            if j not in match or add(match[j],seen):match[j]=i;return True
        return False
    return all(add(i,set()) for i in range(len(edges)))
def both(a,b):
    A=[];B=[];ans=[None,None]
    for t,(x,y) in enumerate(zip(a,b)):
        if x:A.append((t,x))
        if y:B.append((t,y))
        for i,k in enumerate((True,False)):
            if ans[i] is not None:continue
            side=int(not one(A,B,t,k))+2*int(not one(B,A,t,k))
            if side:ans[i]=(t,side)
    if ans[1]:assert ans[0] and ans[0][0]<=ans[1][0]
    return ans
assert both((2,0,0,0),(0,0,1,0))==[(2,1),None]
assert both((2,0,0,0),(0,0,2,0))==[None,None]

PINS={"BTCUSDT-1h-2019-12.zip":"87267b84d9f0e64ec94799d62de6730825c6a44f154ada5ed8c2dd267df78481","BTCUSDT-1h-2020-01.zip":"4ef7fa698b6821493f4c8317bc616d48bcdf5951d32fe6e40aaa7608886e51ca","BTCUSDT-1h-2020-02.zip":"0189065a1b789825448530cb3fdddcefa45ca13b0a6bca181f358c72d3a6d5e6","BTCUSDT-1h-2020-03.zip":"cc36c481c31ef93115d96b5a7045ec2ef737e5339546d6688cb1f677526c6787","BTCUSDT-1h-2020-04.zip":"4f08d13c81cadf8d5fc7afcd0924d084d2f81c7d004323812e7508ad135f89e7","BTCUSDT-1h-2020-05.zip":"1559b30329851938a54e6782cd28dcbf34ec27a6cc82132250db9a357f4eaf5a","BTCUSDT-1h-2020-06.zip":"2ccf45a7307e09dec1fd3622d54057e7e44371bf70a8be1030687f654341799e","BTCUSDT-1h-2020-07.zip":"378b83c163c8d315075189b039b027d705c3ae225461f04c1226569a4edfcb99","BTCUSDT-1h-2020-08.zip":"3b4fbdfe798389a1317e333772f176bce711856d87e68c1b77f09631b0cf4b84","BTCUSDT-1h-2020-09.zip":"46f236c7cd38d72d4a37e80a45e357e7bec48bc89cc6a36c0c17ceb92ce8d101","BTCUSDT-1h-2020-10.zip":"72fe011922ace0851a44ffa51327d75545212a7e8179867d514a5934ce93a6e0","BTCUSDT-1h-2020-11.zip":"c3f3548fd082f0fa63d2138a5aca3b572729f6351de8a20c895a80acd3ae395b","BTCUSDT-1h-2020-12.zip":"c880c8e76e2dbcbed04bc1ddd549949a94a4314520dc1f1becbd881453aa5ede","BTCUSDT-1h-2021-01.zip":"a2fa12bec12d942e58dbc7fb223973bd2173dfccf8e09edc501bda40b3c3638e","BTCUSDT-1h-2021-02.zip":"8cd20f5058dc7585cfa874a3ab0e5fd0096f369c182d8fda80dc16495050e018","BTCUSDT-1h-2021-03.zip":"748783e9715835dd334fbc0cbbff0518962ebbcbe0430acb65f2f506193bad2d","BTCUSDT-1h-2021-04.zip":"e5a33803814e6771c4c85e8f2e28e90e46d40f14ca3180a8c10c305cf07fab74","BTCUSDT-1h-2021-05.zip":"728503d417904afff17b403e66f74c18ed0067d3f8e4215130c8a97180c9fccc","BTCUSDT-1h-2021-06.zip":"9ea9585cf2c938044d2d1b613f451ff9482bd7d2a38da2c9d22cf0c9f00f65ac","BTCUSDT-1h-2021-07.zip":"993a88728e31b4c4e6f3b28442ab251de5ee434fe06865e1b57063a4f91fc8d9","BTCUSDT-1h-2021-08.zip":"5cadb462255761842326a2c4b5fe2a91c8a2135c3ba6dd5f0969877f0722f4be","BTCUSDT-1h-2021-09.zip":"0d344f8ab39d910c148b89fada91256afcb3e8b20eb812ebc158ac8ac527ea07","BTCUSDT-1h-2021-10.zip":"8065fe2ddd9992398b49fb76e83a60e51392e1ecd4b46c438c075d3e5f6e2291","BTCUSDT-1h-2021-11.zip":"64d376e949c3518c3b526cac41322114a2e7287395e9089f0da34e25079c2940","BTCUSDT-1h-2021-12.zip":"b01133a69b22aa7904742a06a892ff3811152377f61e23977051a937afe2fbaa"}
STAMP={2019:"0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c",2020:"cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532",2021:"3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70"}
def main(stamps,archive,ref):
    verify(ref,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383")
    S={};N={};invalid_native_close=Counter()
    for year,h in STAMP.items():
        p=Path(stamps)/f"BTCUSD_bitstamp_1min_{year}.csv.gz";verify(p,h)
        with gzip.open(p,"rt") as f:
            S.update(aggregate(((int(datetime.fromisoformat(r["datetime_utc"]).timestamp()),float(r["open"]),float(r["close"])) for r in csv.DictReader(f)),B(year),B(year+1)))
    for name,h in sorted(PINS.items()):
        p=Path(archive)/name;verify(p,h);yy,mm=map(int,name.removesuffix(".zip").split("-")[-2:]);lo=B(yy,mm);hi=B(yy+1,1) if mm==12 else B(yy,mm+1)
        with zipfile.ZipFile(p) as z:
            with io.TextIOWrapper(z.open(name.removesuffix(".zip")+".csv"),encoding="utf-8") as f:
                prev=lo-3600
                for r in csv.reader(f):
                    t=int(r[0]);assert t%3600000==0 and lo<=t//1000<hi
                    assert t//1000>prev;prev=t//1000
                    if int(r[6])!=t+3599999:
                        invalid_native_close[yy]+=1;continue
                    assert prev+3600 not in N;N[prev+3600]=cls(float(r[1]),float(r[4]))
    with np.load(ref,allow_pickle=False) as g:
        use=(g["t"]>=B(2020))&(g["t"]<B(2022));t,y,p,q=(g[k][use] for k in ("t","y","prior","additive"))
    assert len(t)==731 and np.all(np.diff(t)==86400)

    y=y.astype(bool);pred=q>p;idx=[];feats=[];common=0
    side={1:1,2:-1,3:0}
    for i,o in enumerate(t-86400):
        assert o%86400==0
        a=[S.get(int(o)-(23-j)*3600) for j in range(24)]
        b=[N.get(int(o)-(23-j)*3600) for j in range(24)]
        c=[S.get(int(o)-(24-j)*3600) for j in range(24)]
        if None in (*a,*b,*c):continue
        common+=1
        x,z=both(a,b)
        if x==z:continue
        feat1=[x[0] if x else 24,z[0] if z else 24]
        feat2=[side[v[1]] if v else 0 for v in (x,z)]
        feat3=[next((j for j,s in enumerate(v) if s),24) for v in (a,b)]
        idx.append(i);feats.append([feat1,feat2,feat3])
    idx=np.array(idx);Z=np.array(feats,float);train=t[idx]<B(2021);test=~train;mon=t>=B(2021)
    assert common==716 and int(train.sum())==56 and int(test.sum())==61 and int(mon.sum())==365
    y0=y[mon];base=pred[mon]
    margin=np.log(q/(1-q))-np.log(p/(1-p));assert np.isfinite(margin).all()
    mo=np.array([datetime.fromtimestamp(int(o-86400),timezone.utc).strftime("%Y-%m") for o in t[mon]])
    _,g=np.unique(mo,return_inverse=True)
    draws=np.random.default_rng(17).integers(0,g.max()+1,size=(1000,g.max()+1))
    def ba(x):return float((x[y0].mean()+(~x[~y0]).mean())/2)
    def score(f,b):
        rr=(f==y0)&(b!=y0);hh=(f!=y0)&(b==y0);delta=rr.astype(int)-hh.astype(int)
        W=np.stack([np.bincount(g,weights=j,minlength=g.max()+1) for j in (delta*~y0,delta*y0,~y0,y0)],axis=1)[draws].sum(axis=1)
        return dict(delta=ba(f)-ba(b),repair=int(rr.sum()),harm=int(hh.sum()),changed=int((b!=f).sum()),
            ci95=np.quantile((W[:,0]/W[:,2]+W[:,1]/W[:,3])/2,[.025,.975]).tolist())
    out=dict(arm={},comparisons={},common=common,train_n=int(train.sum()),test_n=int(test.sum()),n=int(mon.sum()),baseline=ba(base))
    preds={}
    for j,key in enumerate(("closure_time","closure_side","first_impulse_time")):
        V=Z[:,j];sd=V[train].std(axis=0);ok=sd>0
        U=(V[:,ok]-V[train][:,ok].mean(axis=0))/sd[ok]
        X=U[train];z=margin[idx[train]];a0=y[idx[train]];beta=np.zeros(X.shape[1]);eye=20*np.eye(len(beta))
        for _ in range(24):
            fit=1/(1+np.exp(-np.clip(z+X@beta,-40,40)))
            beta-=np.linalg.solve((X.T*(fit*(1-fit)))@X+eye,X.T@(fit-a0)+20*beta)
        f=pred.copy();J=idx[test];f[J]=margin[J]+U[test]@beta>0
        f=f[mon];preds[key]=f
        out["arm"][key]=dict(ba=ba(f),dimensions=int(ok.sum()),**score(f,base))
    for k in ("closure_side","first_impulse_time"):
        out["comparisons"][k]=score(preds["closure_time"],preds[k])
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
