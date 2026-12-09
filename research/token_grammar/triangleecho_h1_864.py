"""H1-864: causal closing of a three-spot-leg price discrepancy."""
import csv, io, json, sys, zipfile,time
from hashlib import sha256
from pathlib import Path
from urllib.request import Request,urlopen
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import fit
from research.s3r_exotic.ethphase_source import MONTHS,time_month,next_month
PROTOCOL="c9c25f4b844072fb2d3b02659d6311d0b70a550e"
BASE="https://data.binance.vision/data/spot/monthly/klines/ETHUSDT/1h/"
H=3600

def fetch(folder):
    folder.mkdir(exist_ok=True,parents=True)
    err={}
    for m in (x for x in MONTHS if x[:4]=="2021"):
        n=f"ETHUSDT-1h-{m}.zip"
        a,b=folder/n,folder/(n+".CHECKSUM")
        if a.exists() and b.exists():continue
        try:
            def get(name,limit):
                req=Request(BASE+name,headers={"User-Agent":"TRAME-historical-research/1"})
                with urlopen(req,timeout=12) as res:
                    z=res.read(limit+1)
                    assert len(z)<=limit and res.geturl()==BASE+name
                    return z
            c=get(n+".CHECKSUM",1024)
            time.sleep(.2)
            v=get(n,102400)
            h,fn=c.decode().split()
            assert fn.lstrip("*")==n and h==sha256(v).hexdigest()
            a.write_bytes(v);b.write_bytes(c)
        except Exception as e:
            err[m]=type(e).__name__+(f":{e.code}" if hasattr(e,"code") else "")
    (folder/"fetch-errors.json").write_text(json.dumps(err,sort_keys=True))

def tape(root,name):
    values={};pins={};rejected=0
    for m in MONTHS:
        folder=root/("crossvenue02" if name=="BTCUSDT" else "ethphase_sources" if name=="ETHBTC" else
                     "exotic798/source" if m[:4]=="2020" else "triangle864_sources")
        key=f"{name}-1h-{m}.zip"
        path=folder/key
        if not path.exists():continue
        raw=path.read_bytes();c=(folder/(key+".CHECKSUM")).read_text()
        h,fn=c.split()
        assert fn.lstrip("*")==key and h==sha256(raw).hexdigest()
        pins[m]=h
        seen=set();lo=time_month(m);hi=time_month(next_month(m))
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            fn=key[:-4]+".csv";assert z.namelist()==[fn] and z.getinfo(fn).file_size<1_000_000
            with z.open(fn) as stream:
                for r in csv.reader(io.TextIOWrapper(stream)):
                    s,e=int(r[0]),int(r[6]);t=s//1000+H
                    if s%(H*1000)!=0 or e!=s+H*1000-1 or not lo<=s//1000<hi:
                        rejected+=1;continue
                    p=float(r[4]);v=float(r[5])
                    if not (np.isfinite(p) and p>0 and np.isfinite(v) and v>0):
                        rejected+=1;continue
                    assert t not in seen and t not in values
                    seen.add(t);values[t]=np.log(p)
    return values,pins,rejected

def glyph(a,p,mode):
    n,w=a.shape
    out=np.zeros((n,5));j0=np.full(n,-1);old=np.zeros(n)
    for k in range(w):
        s=np.sign(a[:,k]); pulse=abs(a[:,k])>1e-4;calm=abs(a[:,k])<=.000025
        flip=pulse&(s*old<0)&(j0>=0)
        if mode=="open":hit=pulse&(j0<0)
        elif mode=="flip":hit=flip
        else:hit=calm&(j0>=0)
        hit&=(out[:,0]==0);age=(k-j0)/6;age=np.where(mode=="open",0,age)
        g=np.c_[np.ones(n),np.full(n,(k+1)/6),np.where(mode=="open",s,old),age,
                 np.tanh(100*(p[:,k]-p[np.arange(n),np.maximum(j0,0)]))]
        if mode=="open":g[:,4]=0
        out[hit]=g[hit]
        enter=pulse&((j0<0)|flip)
        j0[calm]=-1;old[calm]=0
        j0[enter]=k;old[enter]=s[enter]
    return out

def check():
    a=np.array([[0,2,.1]])*1e-4;b=a*0
    z=glyph(a,b,"full")
    assert z[0,1]==3/6 and z[0,2]==1
    assert not glyph(np.array([[0,2,-2]])*1e-4,b,"full").any()
    assert glyph(np.array([[0,2,-2]])*1e-4,b,"flip").any()
    np.testing.assert_array_equal(z,glyph(np.c_[a,[.1]],np.c_[b,[0]],"full"))

def run(out):
    check();root=Path(".")
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);px=dict(zip(ht,np.log(hx[:,3])))
    labels=("ETHUSDT","ETHBTC","BTCUSDT")
    inputs=[tape(root,s) for s in labels]
    want=t[:,None]-(3+np.arange(5,-1,-1))*H
    def series(v,t):return np.array([[v.get(z,np.nan) for z in row] for row in t])
    eth,e,b=[series(v,want) for v,_,_ in inputs];e_old=series(inputs[1][0],want-H);btc=series(px,want)
    ok=np.isfinite(np.c_[eth,e,e_old,b,btc]).all(1)
    w=eth-e-b
    # Replace non-finite padding for parsing only; it is never scored or fit.
    m={k:glyph(np.nan_to_num(v),np.nan_to_num(btc),mode) for k,v,mode in
       (("full",w,"full"),("flip",w,"flip"),("open",w,"open"),("late",eth-e_old-b,"full"))}
    dt=int(np.datetime64("2021-01-01","s").astype(int))
    a=ok&(t<dt-20*H);g=ok&(t>=dt);idx=np.flatnonzero(g)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      pin={n:v[1] for n,v in zip(labels,inputs)},rejected={n:v[2] for n,v in zip(labels,inputs)},
      fetch_errors=json.loads((root/"triangle864_sources"/"fetch-errors.json").read_text()),
      btc_reference_sha256=base,n_train=int(a.sum()),n_monitor=int(g.sum()),
      counts={k:[int((a&(x[:,0]>0)).sum()),int((g&(x[:,0]>0)).sum())] for k,x in m.items()})
    out.mkdir(parents=True,exist_ok=True)
    flag=g.sum()>=5000 and result["counts"]["full"][0]>=40 and len(inputs[0][1])>=22
    result["fit"]=bool(flag)
    if flag:
        pp={"base":q.copy()}
        for name,x in m.items():
            closed=x[:,0]>0;t0=a&closed;c=g&closed
            k="cross" if name=="full" else name
            pp[k]=q.copy()
            if t0.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(x,y,t0,np.flatnonzero(c)),0,1)
        result.update(matched=summary(t[g],y[g],p[g],{k:v[g] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
        np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=g,**pp)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    if sys.argv[1]=="fetch":fetch(Path("triangle864_sources"))
    else:run(Path(sys.argv[1]))
