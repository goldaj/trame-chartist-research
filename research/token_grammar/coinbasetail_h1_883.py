"""One-day windows of archived Coinbase M5, paired to exact Bitstamp endpoints."""
from datetime import timedelta
from hashlib import sha256
import json
from pathlib import Path
import sys
import time
from urllib.parse import urlencode
from urllib.request import Request,urlopen
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.s3r_exotic.coinbase_more import YEARS,window,stamp,parse,URL
from research.token_grammar.crossanchor_h1_877 import counts,scores
PROTOCOL="9dd40e08643df45dcc66b1b694aae547cb140036"
STEP=300
KEYS=tuple(y for y in YEARS if y[:4] in ("2017","2019","2021"))


def route(k):
    lo=window(k)[0]+timedelta(days=2);hi=lo+timedelta(days=1)
    fmt=lambda x:x.strftime("%Y-%m-%dT%H:%M:%SZ")
    return lo,hi,URL+"?"+urlencode({"granularity":STEP,"start":fmt(lo),"end":fmt(hi)})


def read_small(raw,lo,hi):
    records=json.loads(raw);assert isinstance(records,list) and 0<len(records)<=300
    rows={};n0=0;outside=0
    for row in records:
        assert len(row)==6
        s,low,high,o,c,v=row
        assert type(s) is int and s%STEP==0 and np.isfinite(row).all()
        assert 0<low<=min(o,c)<=max(o,c)<=high and v>=0
        if not lo<=s<hi:outside+=1;continue
        if v==0:n0+=1;continue
        assert s+STEP not in rows
        rows[s+STEP]=c
    return rows,n0,outside


def fetch(folder):
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    state_path=folder/"attempts.json"
    if state_path.exists():return
    notes={}
    for k in KEYS:
        a,b,u=route(k)
        try:
            q=Request(u,headers={"Accept":"application/json","User-Agent":"TRAME Historical Comparison / 1"})
            with urlopen(q,timeout=8) as r:
                assert r.geturl()==u
                raw=r.read(131073);assert len(raw)<=131072
            read_small(raw,stamp(a),stamp(b))
            (folder/f"{k}.json").write_bytes(raw)
            notes[k]=dict(ok=True)
        except Exception as e:
            notes[k]=dict(ok=False,error=type(e).__name__,http=getattr(e,"code",None))
        time.sleep(.4)
    state_path.write_text(json.dumps(notes,sort_keys=True))


def finish(x,ts,t):
    want=t[:,None]-60*np.arange(4,-1,-1)
    j=np.minimum(np.searchsorted(ts,want),len(ts)-1)
    r=x[j]
    return np.where((ts[j]==want).all(1)&(r[...,4]>0).any(1),r[:,-1,3],np.nan)


def stats(v,d,days):
    c=np.stack([counts(v[days==i],d[days==i]) for i in np.unique(days)])
    draws=np.random.default_rng(20261209).integers(len(c),size=(2000,len(c)))
    a=scores(c.sum(0))[0];b=scores(c[draws].sum(1))[0]
    def dif(m):
        qa=m[...,0]-m[...,1];qb=m[...,2]-m[...,3]
        return (qa[...,0]+qb[...,1]-qa[...,1]-qb[...,0])/2
    return dict(ba=a.tolist(),label_positive=v.sum(0).tolist(),label_disagreement=int((v[:,0]!=v[:,1]).sum()),
                diagonal_contrast=float(dif(a)),ci95=np.nanquantile(dif(b),[.025,.975]).tolist())


def check():
    lo,hi,u=route("2021-08")
    assert (hi-lo).total_seconds()==86400 and lo.weekday()==2 and "granularity=300" in u
    s=stamp(lo)
    raw=json.dumps([[s,1,2,1,2,1],[s-300,1,2,1,2,1],[s+300,1,2,1,2,0]])
    assert read_small(raw,s,stamp(hi))==({s+300:2},1,1)


def run(folder,out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    minute=tr.validate_minute_sources(f,root/"input-manifest.json")
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    bsh={k:x[3] for k,x in zip(ht,hx) if x[4]>0}
    cross=root/"crossvenue03";old=json.loads((cross/"analysis/metrics.json").read_text())["weeks"]
    plan=json.loads((folder/"attempts.json").read_text())
    records={};labs=[];calls=[];days=[];H=tr.H1
    for k in KEYS:
        if not plan[k]["ok"]:continue
        r=(cross/f"coinbase_{k}.json").read_bytes()
        assert sha256(r).hexdigest()==old[k]["sha256"]
        cb,_=parse(r,k);nz={x[0]+H for x in json.loads(r) if x[5]>0};cb={t:v for t,v in cb.items() if t in nz}
        lo,hi,_=route(k);a,z=map(stamp,(lo,hi))
        raw=(folder/f"{k}.json").read_bytes();m5,zero,outside=read_small(raw,a,z)
        t=np.arange(a+2*H,z-H+1,H);assert len(t)==22
        aa=finish(mx,mt,t);aa5=finish(mx,mt,t-STEP)
        s0=0;ok=0;missbase=0
        for j,w in enumerate(t):
            if not all(u in bsh and u in cb for u in (w-H,w,w+H)):
                missbase+=1;continue
            if not (w in m5 and w-STEP in m5 and np.isfinite([aa[j],aa5[j]]).all()):continue
            s0+=1
            if not (aa[j]==bsh[w] and m5[w]==cb[w]):continue
            future=(np.log(bsh[w+H])+np.log(cb[w+H]))/2
            labs.append([future>np.log(bsh[w]),future>np.log(cb[w])])
            calls.append([bsh[w]<bsh[w-H],aa5[j]<bsh[w-H],cb[w]<cb[w-H],m5[w-STEP]<cb[w-H]])
            days.append(k);ok+=1
        records[k]=dict(sha256=sha256(raw).hexdigest(),h1_sha256=old[k]["sha256"],positive_bins=len(m5),
                       zero_bins=zero,outside=outside,base_clock_missing=missbase,matched_before_mark_check=s0,
                       matched_after_mark_check=ok,potential=len(t))
    d=np.array(days)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_hashes=minute,bitstamp_hourly_hash=tr.SOURCE,attempts=plan,records=records,n=len(d),days=len(np.unique(d)))
    if len(d)>=120 and len(np.unique(d))>=6:result["unfitted_witness"]=stats(np.array(labs),np.array(calls),d)
    out.write_text(json.dumps(result,sort_keys=True,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    folder=Path(sys.argv[1])
    if len(sys.argv)>3 and sys.argv[3]=="fetch":fetch(folder)
    run(folder,Path(sys.argv[2]))
