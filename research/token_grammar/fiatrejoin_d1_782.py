"""D1-782: after a quote conflict, the currency with more relative volume."""
import csv,json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
from research.s3r_d1.euroview import native
PROTOCOL="36d68062ba83ab1437ab8cfb4f3f71395b840e1a"
USD_PIN="1d2bb5453ccdc136bab52c805065a77922b4c20128e043ac713bfb5368a0c9c9"
META_PIN="bf17c6ce78f9aabb10f6791868405247418a9f1d2784ea1aac3b0bce2ccffc5c"

def glyph(u,e,share,mode):
    n,w=u.shape
    out=np.zeros((n,6));p=np.sign(np.round(u,12));q=np.sign(np.round(e,12))
    for j in (w-2,w-1):
        a,b,c=j-2,j-1,j
        same=(p[:,a]*q[:,a]>0)&(p[:,c]*q[:,c]>0)
        diff=(p[:,b]*q[:,b]<0)
        h=b-1 if mode=="late" else b
        s=share[:,h]-np.median(share[:,h-5:h],axis=1)
        v=np.sign(np.round(s,12))
        winner=np.where(v>0,q[:,b],p[:,b])
        target=winner if mode!="loser" else -winner
        hit=same&diff&(out[:,0]==0)
        if mode!="plain":hit&=(v!=0)&(p[:,c]==target)
        z=np.c_[np.ones(n),np.full(n,(c-(w-4)+1)/4),v,p[:,c],s,np.tanh(100*(e[:,b]-u[:,b]))]
        out[hit]=z[hit]
    return out


def check():
    u=np.array([[.01]*9+[-.02,.04]])
    e=u.copy();e[0,8]=-.01
    s=np.array([[.1]*8+[.2,.1,.1]])
    z=glyph(u,e,s,"full")
    assert z[0,1]==3/4 and z[0,2]==1 and z[0,3]==-1
    w=u.copy();w[0,9]=.02
    f=e.copy();f[0,9]=.02
    assert not glyph(w,f,s,"full").any() and glyph(w,f,s,"loser").any()
    u[0,10]=-.4;s[0,10]=.9
    np.testing.assert_array_equal(z,glyph(u,e,s,"full"))


def source(root):
    p=root/"input"/"daily_prefix.csv"
    raw=p.read_bytes()
    assert sha256(raw).hexdigest()==USD_PIN
    ds={}
    for r in csv.DictReader(raw.decode().splitlines()):
        t=int(np.datetime64(r["datetime_utc"][:10],"s").astype(int))+tr.DAY
        assert t<=tr.END and t not in ds
        ds[t]=(np.log(float(r["close"])),float(r["volume"]))
    p=root/"daily73"/"metrics.json"
    assert sha256(p.read_bytes()).hexdigest()==META_PIN
    meta=json.loads(p.read_bytes())["sources"]
    es={}
    for y in range(2016,2022):
        i,v=native(root/"euroview_sources",y,False)
        assert i==meta[str(y)] and not (v.keys()&es.keys())
        r=json.loads((root/"euroview_sources"/f"btceur-ohlc-{y}.json").read_bytes())["data"]["ohlc"]
        volume={int(z["timestamp"])+tr.DAY:float(z["volume"]) for z in r}
        es.update({t:(np.log(p),volume[t]) for t,p in v.items()})
    return ds,es,meta


def run(out):
    check();root=Path(".")
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    usd,eur,meta=source(root)
    assert np.array_equal(np.array([usd[k][0]>usd[k-tr.DAY][0] for k in t]),y)
    ts=np.array(sorted(usd))
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ts[(ts>=stamp("2016-01-03"))&(ts<tr.END)]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t)
    y0=np.array([usd[k][0]>usd[k-tr.DAY][0] for k in ts])
    want=ts[:,None]-tr.DAY*np.arange(12,1,-1)
    src=lambda r:np.array([[r.get(d,(np.nan,np.nan)) for d in row] for row in want])
    u=src(usd);e=src(eur)
    good=np.isfinite(u).all((1,2))&np.isfinite(e).all((1,2))&(u[:,:,1]>0).all(1)&(e[:,:,1]>0).all(1)
    su=np.nan_to_num(np.c_[np.zeros(len(ts)),np.diff(u[:,:,0],axis=1)])
    se=np.nan_to_num(np.c_[np.zeros(len(ts)),np.diff(e[:,:,0],axis=1)])
    share=np.nan_to_num(e[:,:,1]/(u[:,:,1]+e[:,:,1]))
    end=stamp("2019-01-01")
    a=good&(ts<end-20*tr.DAY)
    short=a&(ts>=stamp("2018-01-01"))
    adj=good[ii]&(t>=end)
    assert a.sum()>short.sum()>300 and adj.sum()>1000
    pp={"base":q.copy()};counts={}
    for mode in ("full","plain","loser","late"):
        x=glyph(su,se,share,mode);hit=x[:,0]>0
        counts[mode]=[int((a&hit).sum()),int((short&hit).sum()),int((adj&hit[ii]).sum())]
        for tag,train in (("long",a),("short",short)):
            k="cross" if mode=="full" and tag=="long" else mode+"_"+tag
            c=adj&hit[ii];tr0=train&hit
            pp[k]=q.copy()
            if tr0.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(x,y0,tr0,ii[c]),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      euro_archive=meta,reference_daily_sha256=USD_PIN,h1_sha256=tr.SOURCE,reference_sha256=base,
      n_short=int(short.sum()),n_long=int(a.sum()),coverage=int(adj.sum()),counts=counts,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
