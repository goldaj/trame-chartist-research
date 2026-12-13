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
    y=y.astype(bool);pred=q>p;err=y!=pred;idx=[];flags=[[],[]];n=Counter();sides=[Counter(),Counter()];sectors=[[],[]]
    for i,o in enumerate(t-86400):
        assert o%86400==0
        a=[S.get(int(o)-(23-j)*3600) for j in range(24)]
        b=[N.get(int(o)-(23-j)*3600) for j in range(24)]
        c=[S.get(int(o)-(24-j)*3600) for j in range(24)]
        if None in (*a,*b,*c):continue
        idx.append(i)
        for k,r in enumerate((b,c)):
            x,z=both(a,r);flags[k].append(x!=z)
            if x==z:g='same'
            elif x is None or z is None:g='existence'
            elif x[0]==z[0]:g='side_only'
            elif x[1]==z[1]:g='time_only'
            else:g='time_and_side'
            sectors[k].append(g)
            if x:sides[k][f"strict_{x[1]}"]+=1
            if z:sides[k][f"uniform_{z[1]}"]+=1
    idx=np.array(idx);flags=np.array(flags,dtype=bool);assert len(idx)>500
    masks=[]
    for f in flags:
        z=np.zeros(len(y),bool);z[idx[f]]=True;masks.append(z)
    def score(sub):
        Y=y[sub];P=pred[sub]
        return float((P[Y].mean()+(~P[~Y]).mean())/2)
    def stats(i,sub):
        e=masks[i]&sub
        bad=[int(sum(err&e&(y==c))) for c in (0,1)]
        return dict(different=int(e.sum()),errors=bad,
            ideal_gain=sum(bad[c]/(2*sum(sub&(y==c))) for c in (0,1)))
    out=dict(n=len(y),common=len(idx),invalid_native_close=invalid_native_close,same_mask=int(sum(flags[0]&flags[1])),closed_by_side=sides,splits={})
    for key,s in (("2020_21",t>=B(2020)),("2020",t<B(2021)),("2021",t>=B(2021))):
        out["splits"][key]=dict(n=int(s.sum()),common=int(s[idx].sum()),base=score(s),cases=[stats(0,s),stats(1,s)])
    assert len(idx)==716 and [sum(z) for z in flags]==[117,55]
    assert [int(sum(err[idx[z]])) for z in flags]==[58,24]
    cuts=[np.array(s) for s in sectors];tot=[int(sum(y==c)) for c in (0,1)]
    for j,cats in enumerate(cuts):
        H={}
        for cat in ("existence","time_only","side_only","time_and_side","any_side"):
            g=(cats==cat) if cat!="any_side" else np.isin(cats,("side_only","time_and_side"))
            e=idx[g];bc=[int(sum(err[e]&(y[e]==c))) for c in (0,1)]
            ideal=sum(bc[c]/(2*tot[c]) for c in (0,1))
            H[cat]=dict(n=len(e),errors=bc,ceiling=score(t>=B(2020))+ideal)
        out.setdefault("attribution",[]).append(H)
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
