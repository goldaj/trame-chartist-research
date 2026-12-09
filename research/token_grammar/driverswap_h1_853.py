"""H1-853: first expanding-volume transition to size rather than count."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
from research.s3r_exotic.binance_flows import load_flows,window,check as check_source
PROTOCOL="552fa684fdf13bf37c1a20db9b1f44b27c9c0f22"
H=3600

def scan(v,c):
    v=np.log(np.maximum(v,1e-14));c=np.log(np.maximum(c,1))
    vc=np.round(np.diff(v,axis=1),12)
    cc=np.round(np.diff(c,axis=1),12)
    sc=np.round(vc-cc,12)
    up=(cc>0)&(sc<0);down=(cc<0)&(sc>0)
    n,w=vc.shape
    out={k:np.zeros((n,5)) for k in ("cross","reverse","volume","no_volume")}
    for j in range(1,w):
        grow=(vc[:,j-1]>0)&(vc[:,j]>0)
        swap=up[:,j-1]&down[:,j]
        re=down[:,j-1]&up[:,j]
        x=np.c_[np.ones(n),np.full(n,(j+2)/8),np.clip(
            np.c_[cc[:,j-1],cc[:,j],vc[:,j-1]+vc[:,j]],-2,2)/2]
        for k,r in zip(out,(swap&grow,re&grow,grow,swap)):
            hit=r&(out[k][:,0]==0);out[k][hit]=x[hit]
    return out


def check():
    check_source()
    v=np.array([[10.,12.,15.,12.]])
    c=np.array([[10.,15.,12.,9.]])
    x=scan(v,c)
    assert x["cross"][0,1]==3/8 and np.all(x["reverse"]==0)
    assert not scan(v,np.array([[10.,11.,12.,13.]]))["cross"][0,0]
    assert not scan(v[:,:2],c[:,:2])["cross"][0,0]
    np.testing.assert_array_equal(x["cross"],scan(v[:,:3],c[:,:3])["cross"])


def run(out):
    check();root=Path(".")
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    tape,bpins,bad=load_flows(root/"crossvenue02")
    raw,ok=window(t-3*H,tape,8)
    raw=raw[:,::-1];vol=raw[:,:,0];c=raw[:,:,2]
    ok&=(vol>0).all(1)&(c>0).all(1)
    b2019=int(np.datetime64("2019-01-01","s").astype(int))
    b2018=int(np.datetime64("2018-01-01","s").astype(int))
    tr_long=(t < b2019-20*H)&ok
    tr_short=tr_long&(t>=b2018)
    ev=(t>=b2019)&ok
    assert tr_long.sum()>tr_short.sum()>7000 and ev.sum()>20000
    mat=scan(vol,c)
    pp={"base":q.copy()};counts={}
    for name,x in mat.items():
        cuts=x[:,0]>0
        counts[name]={k:int((mask&cuts).sum()) for k,mask in
                      (("long",tr_long),("short",tr_short),("eval",ev))}
        assert counts[name]["long"]>80
        for tag,train in (("long",tr_long),("short",tr_short)):
            key="cross" if (name,tag)==("cross","long") else name+"_"+tag
            pp[key]=q.copy()
            at=ev&cuts
            pp[key][at]=np.clip(q[at]+.5*fit(x,y,train&cuts,at),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      binance_zip_sha256=bpins,binance_rows=len(tape),binance_bad_fields=bad,
      h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(tr_short.sum()),n_long=int(tr_long.sum()),
      n_eval=int(ev.sum()),closed=counts,
      matched=summary(t[ev],y[ev],p[ev],{k:w[ev] for k,w in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=ev,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
