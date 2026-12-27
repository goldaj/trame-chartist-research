import os
for k in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import datetime as dt, json, calendar, hashlib, sys, math, zipfile, csv, io
from pathlib import Path
BTC_HASHES=["bbbdafc4ed9c907508658897f0a8952d5a0ded98b2d6b5acd8b79ba49db981fe","ab042e9d8c852655ec208635db78b672100a3f78df446b8f7de083bac519d9ef","edaff15361d551c68b0d8b2cea1c60aff6605579378dab01f6456ded3a3c1cee","ff873b907b8c4d0866bbef1d04482c42eb9f1b55ee03a40b7bb642bca59bbafd"]
ZEC_EXPECTED={"ZECBTC-1d-2018-01.zip":"e16781bf1d5428cbb3fd371ddb611513209efde8b887584d08d06d8a5c218786","ZECBTC-1d-2018-02.zip":"52c31edb067e6f13d0a0052ccd874ea3b2d748b280c2a18d61ae60d21db5ce42","ZECBTC-1d-2018-03.zip":"3c0adc5afd12a5c93d4d5dea0c1a605c6829e7300ccde403039c4df14d026127","ZECBTC-1d-2018-04.zip":"3f2b281c00d95ba1f84a57615d2bf090f423560606fcad6ba6053a5572a8cce6","ZECBTC-1d-2018-05.zip":"a133a4ed422c21bd826aabb7ab6760a8082901c85eb18b51006923469db37835","ZECBTC-1d-2018-06.zip":"359f35fd4133bc789571fde7f2b5094c19265aac77b9ec7cedb41a10aaedef8c","ZECBTC-1d-2018-07.zip":"71cea685ca54a2a53659744cc6df07faa83d39257d7b09bf4df80b3749a3959a","ZECBTC-1d-2018-08.zip":"ef2379af2b4cebff3daf8f9be1abfeecc5b4d69cdac03ede0dec541b25bf3c55","ZECBTC-1d-2018-09.zip":"24bf992cc2fec978df5fe3c2afd9ef27444eff069738ffeb9401085776509917","ZECBTC-1d-2018-10.zip":"714fb4d37f34d422b414983f4646df7596442b09bafae11ea01a645a1ca1110e","ZECBTC-1d-2018-11.zip":"49115bc519b140ae5065638a37e333f98e30b78f41c4c4f75897f3b5b7da650f","ZECBTC-1d-2018-12.zip":"5a6b21a061e3db82456dd4c8b1f38d9a37a12cee20c8dfd0f88c14918587641c","ZECBTC-1d-2019-01.zip":"a814506266d4febb884c34435bafac2b55c8317c7114596b7eae48c6ec2672c6","ZECBTC-1d-2019-02.zip":"29c34a59fec5802edf0364fb0db1316f5a331f2aa2e080b4c8507a3b2f8e9461","ZECBTC-1d-2019-03.zip":"18a96e6c06a2b578528dd09e3cd2c37a37c07b19529066accb2848f38bcae24b","ZECBTC-1d-2019-04.zip":"ab284fd76374b2fdc82dd7a0f59016609eff4ff56b19b1ec924ced2615c7b4cb","ZECBTC-1d-2019-05.zip":"ca144ef6824759547089595f4e7f9cb14431b0828d59ce974e716d87e348f2b4","ZECBTC-1d-2019-06.zip":"849a8cb96b730267e864f1113eb51a2e30c41f8dad5292910ffb7d5c1ca40f8e","ZECBTC-1d-2019-07.zip":"c029ca6e854528aa3aa67e9e4b17ea6948d770e4dfbba8d0acaba43f7808b7ad","ZECBTC-1d-2019-08.zip":"416f44d1023766a5486d49715c3ccee99c44906f433e8872e0265451064feafb","ZECBTC-1d-2019-09.zip":"c7df8e4552f6346614eabf2a4f01e5b98f790200aee7c38d3cfb30941a69db68","ZECBTC-1d-2019-10.zip":"53318a6288bf12dd51c40306e5d3ed9cb1c9af850de4b8114912fbd034e4d960","ZECBTC-1d-2019-11.zip":"645cc239f6d470d94148d7d26586c88e7954d9a6fc652d1a99e886d74f371569","ZECBTC-1d-2019-12.zip":"6d9cacdc920ba50d8b4e13374d92c8c5db1cbfdb6bd79fd74f223ad45df85fab","ZECBTC-1d-2020-01.zip":"35e3f280f108a099e1d573035bca81524db1c5cede2d66cdf69d23dbbcbe0216","ZECBTC-1d-2020-02.zip":"0568986395d4b9c5da5e8c2266c5e642b7abca0d7e12c0fb62ada058b7f8fafe","ZECBTC-1d-2020-03.zip":"fc8d282cee2077fba6afb2849f024326e296b1172a5f1892390e82981ae78f3e","ZECBTC-1d-2020-04.zip":"6d2ad4fe9032c475c938337221399c5646be82940a4870c5aba6d23c098294fd","ZECBTC-1d-2020-05.zip":"d69d156f000b58258543c35520eed20b81c5b962c354cdcd95d9cdab378cd020","ZECBTC-1d-2020-06.zip":"4fbb1070d771a6082676a95be034b307a186187c62710f616ac0c793b394215d","ZECBTC-1d-2020-07.zip":"c0ec46b6ec1ce115ecb92fe2b84503436cbf4408d9c3c358ba518645d94a602d","ZECBTC-1d-2020-08.zip":"64e779dd739d04237f7d10b846de073312202661f5b09bbc5b4a5b309ddabf22","ZECBTC-1d-2020-09.zip":"52b42c3a122e4aa74e3f9aac51d611b4479acf5c77cf9e0c20b3e0ec6f6753a2","ZECBTC-1d-2020-10.zip":"edd449cb38890ad7f1674edcf7308552a6dd5bbac66ec675d7b31f39365ff00f","ZECBTC-1d-2020-11.zip":"91b460f59e842ad1a34efd2e924c646188feb06da4a707be470340074e8d0c77","ZECBTC-1d-2020-12.zip":"c56ca6be55d9b6d301604791690e47a50c24e9c6166b5a70608da86e823b7baa","ZECBTC-1d-2021-01.zip":"0ac9653ec2263378ae7dd5194c5dd17c3c4a66b98f81e136a41ad98083df458f","ZECBTC-1d-2021-02.zip":"27a16097f0db212959c0a475cde1e560b5cede5faafa4c579aec1d89430fedf4","ZECBTC-1d-2021-03.zip":"50c44c5724023867f74f15ee89dc99a29add62abc4ec95ab82b4080ee4e33936","ZECBTC-1d-2021-04.zip":"8f65c55a1d7e8d0246893a81812ce933148f67a9b7c9f64703bb11dc12790e01","ZECBTC-1d-2021-05.zip":"09cb5b94f2d73433e126b8c4f9526a77f04c564f2638fff0733f95dd81c7f753","ZECBTC-1d-2021-06.zip":"a5e6475fd7ad02ab7bb3ae8f2af53ef0230767bc3cf1a805e30abfd8d8531813","ZECBTC-1d-2021-07.zip":"32d6e870cbf7a54cbebba2f7cb59cc3358176689eabe1ffbb5174f531f2a126b","ZECBTC-1d-2021-08.zip":"d2bb3a2888fce8855e5c08a4af1960bb592a4d59a4bed72db3b50ec197eb339b","ZECBTC-1d-2021-09.zip":"97a67e295b3dfbf40410cc9611a0b9ce7e47c5a58e4d35f6065f29c2fb5ffa35","ZECBTC-1d-2021-10.zip":"b99047041b7c6fbe23c47afb7afe1c250a861deef624c7c29c18b38c5952bf61","ZECBTC-1d-2021-11.zip":"7b615802de2b3d98e66cfe0f7d9a1e7303cd11caf4b67c8edcb75843231c2826","ZECBTC-1d-2021-12.zip":"f4657e13cf20c3703eea398b12ddfed2c955fb95a13afeda7807bf9d52924368"}
def read_btc(roots):
    ts=[];vals=[]
    for j,y in enumerate(range(2018,2022)):
        raw=(Path(roots[j>=2])/f"{y}.json").read_bytes()
        assert hashlib.sha256(raw).hexdigest()==BTC_HASHES[j],y
        a=json.loads(raw)["data"];assert a["pair"]=="BTC/USD"
        start=int(dt.datetime(y,1,1,tzinfo=dt.timezone.utc).timestamp());n=365+calendar.isleap(y);end=start+n*86400
        rows=[r for r in a["ohlc"] if start<=int(r["timestamp"])<end];assert len(rows)==n
        for i,r in enumerate(rows):
            t=int(r["timestamp"]);assert t==start+i*86400
            o,h,l,c,v=[float(r[k]) for k in ("open","high","low","close","volume")]
            assert 0<l<=min(o,c)<=max(o,c)<=h and v>=0 and all(map(math.isfinite,(o,h,l,c,v)))
            ts.append(t);vals.append(c)
    return ts,vals
def read_zec(root):
    ts=[];vals=[];hashes={}
    for y in range(2018,2022):
        for m in range(1,13):
            name=f"ZECBTC-1d-{y}-{m:02d}.zip";p=Path(root)/name;raw=p.read_bytes()
            parts=(Path(root)/(name+".CHECKSUM")).read_text().split();assert len(parts)==2 and parts[1]==name
            h=hashlib.sha256(raw).hexdigest();assert h==parts[0] and h==ZEC_EXPECTED[name];hashes[name]=h
            start=int(dt.datetime(y,m,1,tzinfo=dt.timezone.utc).timestamp());n=calendar.monthrange(y,m)[1]
            with zipfile.ZipFile(io.BytesIO(raw)) as z:
                assert z.namelist()==[name[:-4]+".csv"]
                a=list(csv.reader(io.StringIO(z.read(z.namelist()[0]).decode())))
            assert len(a)==n,(name,len(a),n)
            for i,r in enumerate(a):
                assert len(r)==12
                t=int(r[0]);assert t==(start+i*86400)*1000 and int(r[6])==t+86400000-1
                o,hi,lo,c,v=map(float,r[1:6]);assert 0<lo<=min(o,c)<=max(o,c)<=hi and v>=0 and all(map(math.isfinite,(o,hi,lo,c,v)))
                ts.append(t//1000);vals.append(c)
    assert len(ts)==1461 and len(set(ts))==1461
    return ts,vals,hashes
def state(c,t):
    r=np.log(c[t]/c[t-1]);h=np.abs(np.log(c[t-30:t]/c[t-31:t-1]))
    return 2*int(r>0)+int(abs(r)>=np.median(h))
def features(d,t,i):
    a=state(d[i],t);b=state(d[1-i],t-1);lag=state(d[1-i],t-8)
    return [a//2,a,2*(a//2)+b//2,a*4+b,a*4+lag,b//2]
def ba(y,p):return float(np.mean([np.mean(p[y==k]==k) for k in (0,1)]))
def run(roots):
    ts,c=read_btc(roots[:2]);zt,z,h=read_zec(roots[2]);assert ts==zt
    d=np.array([c,z]);fixture=d[:,:100].copy();f=features(fixture,50,0);fixture[1,50:]*=7;fixture[0,51:]*=2;assert features(fixture,50,0)==f
    t=np.arange(40,len(ts)-1);dates=np.array(ts)[t+1];mask=dates<1577836800;assert len(t[~mask])==731
    rng=np.random.default_rng(20261227);nte=int((~mask).sum());starts=rng.integers(0,nte,size=(1000,math.ceil(nte/30)));ix=((starts[:,:,None]+np.arange(30))%nte).reshape(1000,-1)[:,:nte]
    out=[]
    for i,asset in enumerate(["BTCUSD","ZECBTC"]):
        f=np.array([features(d,int(v),i) for v in t]);y=(d[i,t+1]>d[i,t]).astype(int);ty=y[mask];ey=y[~mask];tf=f[mask];ef=f[~mask];prior=ty.mean();ln=np.bincount(tf[:,0],minlength=2);lk=np.bincount(tf[:,0],weights=ty,minlength=2);pred=[];fallback=[]
        for j in range(6):
            n=np.bincount(tf[:,j],minlength=16);k=np.bincount(tf[:,j],weights=ty,minlength=16);a=ef[:,j];b=ef[:,0]
            p=np.where(n[a]>=20,(k[a]+1)/(n[a]+2),np.where(ln[b]>=20,(lk[b]+1)/(ln[b]+2),prior));pred.append((p>prior).astype(int));fallback.append(int((n[a]<20).sum()))
        yb=ey[ix];n0=(yb==0).sum(axis=1);n1=(yb==1).sum(axis=1);res=[]
        for j,name in enumerate(["LAST","OWN","OTHER","DETAIL","LAG","OTHER-ONLY"]):
            q=pred[j];vs={}
            for k,base in [(0,"LAST"),(1,"OWN")]:
                delta=(q==ey).astype(int)-(pred[k]==ey).astype(int);b=delta[ix];ds=((b*(yb==0)).sum(axis=1)/n0+(b*(yb==1)).sum(axis=1)/n1)/2
                vs[base]={"delta":ba(ey,q)-ba(ey,pred[k]),"lower":float(np.sort(ds)[49]),"repairs":int((delta==1).sum()),"harms":int((delta==-1).sum()),"flips":int((q!=pred[k]).sum())}
            res.append({"name":name,"ba":ba(ey,q),"fallback":fallback[j],"vs":vs})
        out.append({"target":asset,"results":res})
    return {"fixtures":"PASS","train":int(mask.sum()),"test":nte,"source_rows":len(ts),"btc_hashes":BTC_HASHES,"zec_hashes":h,"results":out}
if __name__=="__main__":
    assert len(sys.argv)==4
    print(json.dumps(run(sys.argv[1:]),sort_keys=True,indent=2))
