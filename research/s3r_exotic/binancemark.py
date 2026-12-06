"""Sensitivity of unchanged Bitstamp predictions to Binance native price marks."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
from io import BytesIO,TextIOWrapper
import json
from pathlib import Path
from urllib.request import Request,urlopen
import zipfile
import numpy as np
from research.s3r_exotic.binance_full import load_month,time_month,next_month
from research.s3r_exotic.dr8 import H1,confusion,ba
from research.s3r_exotic.reckon import record

PROTOCOL="7473b3104ba7e3518f8afd532f082e2cb3cd871d"
URL="https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1m/"
MONTHS=[f"{y}-11" for y in range(2017,2022)]
DAY=24*H1


def get(path,limit):
    with urlopen(Request(URL+path,headers={"User-Agent":"TRAME-historical-research/1"}),timeout=45) as r:
        assert r.status==200 and r.geturl()==URL+path
        z=r.read(limit+1)
        assert len(z)<=limit
        return z


def minutes(folder,m,fetch):
    base=f"BTCUSDT-1m-{m}.zip"
    p=folder/base
    check=folder/(base+".CHECKSUM")
    if fetch and not (p.exists() and check.exists()):
        tag=get(base+".CHECKSUM",1000)
        raw=get(base,12_000_000)
    else:
        tag,raw=check.read_bytes(),p.read_bytes()
    sig,name=tag.decode("ascii").split()
    if name.lstrip("*")!=base or sig!=sha256(raw).hexdigest():
        raise ValueError(f"{m}: bad M1 fingerprint")
    px={}
    seen=set()
    bad=0
    lo,hi=time_month(m),time_month(next_month(m))
    with zipfile.ZipFile(BytesIO(raw)) as z:
        member=base.removesuffix(".zip")+".csv"
        assert z.namelist()==[member] and z.getinfo(member).file_size<25_000_000
        with z.open(member) as f:
            for a in csv.reader(TextIOWrapper(f,encoding="ascii")):
                assert len(a)==12
                s,e=int(a[0]),int(a[6])
                c=float(a[4])
                if s%60000!=0 or e!=s+59999 or not lo<=s//1000<hi or not np.isfinite(c) or c<=0.:
                    bad+=1
                    continue
                end=s//1000+60
                if end in seen:
                    px.pop(end,None)
                    bad+=1
                    continue
                seen.add(end)
                px[end]=c
    if fetch:
        p.write_bytes(raw)
        check.write_bytes(tag)
    return dict(sha256=sig,n=len(px),invalid=bad,bytes=len(raw)),px


def means(t,px,ph):
    hh=np.array([ph.get(a,np.nan) for a in t])
    now=np.array([[px.get(a-j*60,np.nan) for j in range(5)] for a in t])
    ok=np.isfinite(hh)&np.isfinite(now).all(1)&(hh>0.)&(now>0.).all(1)
    deviation=np.abs(1e4*np.log(np.divide(now[:,0],hh,out=np.ones(len(t)),where=ok)))
    return hh,np.median(now,axis=1),ok&(deviation<=1.)


def check():
    t=np.array([H1,2*H1])
    ph={H1:10.,2*H1:15.}
    p={a-j*60:float(10+i*5-j) for i,a in enumerate(t) for j in range(5)}
    a,b,c=means(t,p,ph)
    np.testing.assert_array_equal(a,[10.,15.])
    np.testing.assert_array_equal(b,[8.,13.])
    np.testing.assert_array_equal(c,[True,True])
    p[2*H1-120]=np.nan
    np.testing.assert_array_equal(means(t,p,ph)[2],[True,False])


def run(root,folder,hour,out,fetch):
    check()
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    a,ha=record(root,54)
    b,hb=record(root,115)
    for k in ("t","y","prior","cut"):
        np.testing.assert_array_equal(a[k],b[k])
    t,y,prior=(a[k] for k in ("t","y","prior"))
    assert t.max()<time_month("2022-01") and len(t)==43800
    with ThreadPoolExecutor(max_workers=2 if fetch else 1) as pool:
        raws=list(pool.map(lambda m:minutes(folder,m,fetch),MONTHS))
    mm={}
    cs=[]
    blocks=[]
    brier=[]
    labels=("Bitstamp","Binance_CC","Binance_MC","Binance_CM","Binance_MM")
    for m,(meta,px) in zip(MONTHS,raws):
        tag,ph=load_month(hour,m,False)
        lo,hi=time_month(m),time_month(next_month(m))
        masks=(t>=lo+2*H1)&(t<hi)
        ts=t[masks]
        h0,b0,v0=means(ts-H1,px,ph)
        h1,b1,v1=means(ts,px,ph)
        use=v0&v1
        take=np.flatnonzero(masks)[use]
        assert len(take)>0
        ylist=(y[take],(h1>h0)[use],(h1>b0)[use],(b1>h0)[use],(b1>b0)[use])
        q=(a["cut"][take],b["min5"][take])
        cm=np.stack([[confusion(yy,p,prior[take]) for p in q] for yy in ylist])
        dates=t[take]//DAY
        blocks.append(np.stack([cm[:,:,dates==i].sum(2) for i in np.unique(dates)]))
        cs.append(cm.sum(2))
        brier.append([[float(np.sum((p-yy)**2)) for p in q] for yy in ylist])
        mm[m]=dict(M1=meta,H1_sha256=tag["sha256"],eligible=int(masks.sum()),matched=len(take),
                  agree_count=[int((yy==ylist[1]).sum()) for yy in ylist])
    draws=np.random.default_rng(20261206)
    bc=ba(sum(m[draws.integers(len(m),size=(2000,len(m)))].sum(1) for m in blocks))
    d=bc[:,:,0]-bc[:,:,1]
    result=ba(np.stack(cs).sum(0))
    gaps=result[:,0]-result[:,1]
    pair={}
    for i in (2,3):
        pair[labels[i]]=dict(delta=float(gaps[i]-gaps[1]),adjusted=np.quantile(d[:,i]-d[:,1],[.0125,.9875]).tolist())
    matched=sum(v["matched"] for v in mm.values())
    payload=dict(n=matched,rows=labels,models=["cut","censored"],ba=result.tolist(),
        brier=(np.sum(brier,axis=0)/matched).tolist(),gaps=gaps.tolist(),
        gap_ci95=np.quantile(d,[.025,.975],axis=0).T.tolist(),contrasts=pair,sources=mm,
        protocol=PROTOCOL,upstream_content_sha256=[ha,hb],numpy=np.__version__,
        implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(payload,indent=2,sort_keys=True,allow_nan=False)+"\n")
    print(json.dumps({k:v for k,v in payload.items() if k!="sources"}))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--hours",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--fetch",action="store_true")
    args=p.parse_args()
    run(args.root,args.private,args.hours,args.out,args.fetch)
