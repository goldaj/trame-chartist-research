"""H1-869: pressure circulation completed by the missing edge."""
import csv, io, json, sys, zipfile,time
from hashlib import sha256
from pathlib import Path
from urllib.request import Request,urlopen
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import fit
from research.s3r_exotic.ethphase_source import MONTHS,time_month,next_month
PROTOCOL="25bf50db69746bb6134e0cf3c36490ae25c1532b"
H=3600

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
                    assert len(r)==12
                    total,buy=float(r[7]),float(r[10])
                    assert np.isfinite(total) and 0<=buy<=total
                    if total==0:
                        rejected+=1;continue
                    assert t not in seen and t not in values
                    seen.add(t);values[t]=2*buy/total-1
    return values,pins,rejected

def glyph(a,mode):
    n,w,_=a.shape
    out=np.zeros((n,6))
    sign=np.sign(a)
    for k in range(w):
        s=sign[:,k,0]
        all3=(s!=0)&(sign[:,k]==s[:,None]).all(1)
        if k:
            not_yet=sign[:,k-1]!=s[:,None]
            path=not_yet.sum(1)==1
            j=np.argmax(not_yet,axis=1)
        else:
            path=np.zeros(n,bool);j=np.zeros(n,int)
        hit=(out[:,0]==0)&all3
        if mode!="any":hit&=path
        out[hit]=np.c_[np.ones(n),np.full(n,(k+1)/6),s,
           path*np.where(j==0,1,np.where(j==2,-1,0)),
           path*np.where(j==1,1,np.where(j==2,-1,0)),np.abs(a[:,k]).min(1)][hit]
    return out

def check():
    a=np.array([[[1,1,-1],[1,1,1]], [[-1,-1,-1],[1,1,1]]])
    z=glyph(a,"full")
    assert tuple(z[0])==(1,2/6,1,-1,-1,1) and not z[1].any()
    assert glyph(a,"any")[:,0].all()
    np.testing.assert_array_equal(z[:1],glyph(np.concatenate((a[:1],-a[:1]),axis=1),"full"))

def run(out):
    check();root=Path(".")
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    labels=("ETHUSDT","ETHBTC","BTCUSDT")
    inputs=[tape(root,s) for s in labels]
    want=t[:,None]-(3+np.arange(5,-1,-1))*H
    def series(v,t):return np.array([[v.get(z,np.nan) for z in row] for row in t])
    eth,e,b=[series(v,want) for v,_,_ in inputs];e_old=series(inputs[1][0],want-H)
    ok=np.isfinite(np.c_[eth,e,e_old,b]).all(1)
    w=np.nan_to_num(np.stack((b,e,-eth),2));old=np.nan_to_num(np.stack((b,e_old,-eth),2))
    m={k:glyph(v,mode) for k,v,mode in
       (("full",w,"full"),("any",w,"any"),("late",old,"full"))}
    m["state"]=np.c_[np.ones(len(t)),w[:,-1,:],w.mean(1)]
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
        result["changed"]={k:int(((v>p)!=(q>p)).sum()) for k,v in pp.items()}
        result.update(matched=summary(t[g],y[g],p[g],{k:v[g] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
        np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=g,**pp)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
