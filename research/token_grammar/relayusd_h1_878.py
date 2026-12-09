"""H1-878: a change of rank between two direct BTC/USD tape returns."""
from hashlib import sha256
import json
from pathlib import Path
import sys
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import fit
from research.s3r_exotic.coinbase_more import YEARS,window,stamp,parse
PROTOCOL="cbbbc634c779c4cc8c8d73bd299d7d2c91212b4e"


def glyph(a,b,mode):
    diff=abs(a)-abs(b);dom=np.where(abs(diff)>1.e-5,np.sign(diff),0.)
    ok=a*b>0
    hit=dom[:,:-1]*dom[:,1:]==-1
    if mode!="loose":
        hit&=ok[:,:-1]&ok[:,1:]
        hit&=(a[:,:-1]*a[:,1:]<0) if mode=="reverse" else (a[:,:-1]*a[:,1:]>0)
    j=hit.argmax(1);closed=hit.any(1);i=np.arange(len(a))
    p=abs(diff)/np.maximum(abs(a)+abs(b),1e-14)
    out=np.c_[closed,(j+2)/6,np.sign(a[i,j+1]),-dom[i,j+1],p[i,j],p[i,j+1]]
    out[~closed]=0
    return out


def check():
    a=np.array([[.03,.02,.02]]);b=np.array([[.01,.025,.02]])
    z=glyph(a,b,"full")
    assert z[0,1]==2/6 and z[0,3]==1
    np.testing.assert_array_equal(z,glyph(a[:,:2],b[:,:2],"full"))
    a[:,1]*=-1;b[:,1]*=-1
    assert not glyph(a,b,"full").any() and glyph(a,b,"reverse")[0,0]==1


def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);a={k:np.log(v) for k,v,w in zip(ht,hx[:,3],hx[:,4]) if w>0}
    folder=root/"crossvenue03";old=json.loads((folder/"analysis/metrics.json").read_text())["weeks"]
    ix=[];u=[];v=[];ya=[];yb=[];week_counts={}
    H=tr.H1
    for year in YEARS:
        raw=(folder/f"coinbase_{year}.json").read_bytes()
        pin=sha256(raw).hexdigest();assert pin==old[year]["sha256"]
        nz={r[0]+H for r in json.loads(raw) if np.isfinite(r[5]) and r[5]>0}
        cb,ignored=parse(raw,year);b={k:np.log(v0) for k,v0 in cb.items() if k in nz}
        lo,hi=map(stamp,window(year));j=np.flatnonzero((t>=lo+11*H)&(t<hi));count=0
        for i in j:
            w=t[i]-H*np.arange(10,2,-1)
            if not all(k in a and k in b for k in w):continue
            if not all(k in a and k in b for k in (t[i]-H,t[i])):continue
            future=(a[t[i]]+b[t[i]])/2
            assert bool(a[t[i]]>a[t[i]-H])==y[i]
            ya.append(future>a[t[i]-H]);yb.append(future>b[t[i]-H])
            u.append([a[k] for k in w]);v.append([b[k] for k in w]);ix.append(i);count+=1
        week_counts[year]=dict(count=count,possible=len(j),sha256=pin,out_of_window=ignored)
    ix=np.array(ix);assert len(np.unique(ix))==len(ix)
    A=np.diff(u,axis=1);B=np.diff(v,axis=1)
    data={name:glyph(A[:,1:],B[:,:-1] if name=="late" else B[:,1:],
        "full" if name=="late" else name) for name in ("full","loose","reverse","late")}
    cutoff=int(np.datetime64("2020-01-01","s").astype(int))
    ct=t[ix];train=ct<cutoff-20*H;mon=ct>=cutoff;me=ix[mon]
    pred={"base":q.copy()};counts={};fits={}
    for name,x in data.items():
        closed=x[:,0]>0
        a=train&closed;ev=mon&closed
        k="cross" if name=="full" else name
        counts[k]=[int(a.sum()),int(ev.sum())]
        use=a.sum()>=60 and mon.sum()>=300 and ev.any()
        fits[k]=bool(use)
        pred[k]=q.copy()
        if use:pred[k][ix[ev]]=np.clip(q[ix[ev]]+.5*fit(x,y[ix],a,np.flatnonzero(ev)),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      bitstamp_sha256=tr.SOURCE,reference_sha256=base,n_train=int(train.sum()),n_monitor=int(mon.sum()),
      counts=counts,fits=fits,weeks=week_counts)
    adjusted={k:v[me] for k,v in pred.items()}
    for name,lab in (("canonical",y[me]),("start_A",np.array(ya)[mon]),("start_B",np.array(yb)[mon])):
        result[name]=summary(t[me],lab,p[me],adjusted)
    result["pooled"]=summary(t,y,p,pred)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2,allow_nan=False)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=me,**pred)


if __name__=="__main__":
    run(Path(sys.argv[1]))
