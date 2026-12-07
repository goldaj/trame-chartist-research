"""Three frozen D1 regimes route M1/H1 glyphs to distinct dictionaries."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
DAY=tr.DAY
END=tr.END
PROTOCOL="e7c6d2c2cfc7e5ad6bcd927a369ba87b4daa8bfd"

def state(c):
    return np.digitize(c[:,0],[-.25,.25],right=False) - (c[:,0]==.25)

def route(a,b,c,phase):
    s=state(phase)
    u=np.c_[a,b]
    return np.c_[c, *(u*(s==k)[:,None] for k in range(3))]

def test():
    tr.check()
    u=np.repeat(np.eye(1,4),2,axis=0)
    c=np.array([[-.8,0,0,0],[.8,0,0,0]])
    a=route(u,u,c,c)
    assert a[0,4]==1 and a[1,4]==0 and a[1,20]==1
    np.testing.assert_array_equal(state(np.array([[-.25],[.25],[.5],[-.5]])),[1,1,2,0])
    x=route(u,u,c,c[::-1])
    np.testing.assert_array_equal(a[0,4:],x[1,4:])

def run(folder,manifest,out):
    test()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pins=tr.validate_minute_sources(folder,manifest)
    dat,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dat[k] for k in ("t","y","prior","cut"))
    o=t-3600
    assert len(t)==43800 and t.max()<END
    ht,hp,_=tr.read("H1",folder)
    mt,mp,_=tr.read("M1",folder)
    dt,dp=tr.daily(ht,hp)
    dc=dp[:,-1]
    a,aa=tr.take(mt+60,mp,o-120,60,30)
    b,bb=tr.take(ht+3600,hp,o,3600,6)
    c,cc=tr.take(dt,dc,o,DAY,7,True)
    stale,la=tr.take(dt,dc,o-7*DAY,DAY,7,True)
    lb=la
    a,b,c,stale=map(tr.glyph,(a,b,c,stale))
    ok=aa&bb&cc&la
    basic=np.c_[a,b,c]
    obs=dict(fine=a,native=b,coarse=c,concat=basic,cross=route(a,b,c,c),
             shift=route(a,b,c,stale),duplicated=np.tile(basic/np.sqrt(2),2))
    predictions={k:q.copy() for k in ("base",*obs)}
    month=tr.month(t)
    joined=np.zeros(len(t),bool)
    for m in np.unique(month):
        cut=int(m.astype("datetime64[s]").astype(int))
        trn=ok&(t<cut-20*3600)
        ev=ok&(month==m)
        if trn.sum()<720 or not ev.any(): continue
        joined|=ev
        for k,v in obs.items(): predictions[k][ev]=tr.fit(v,q,y,trn,ev)
    assert joined.any() and all(np.array_equal(z[~joined],q[~joined]) for z in predictions.values())
    err=float(np.max(np.abs(predictions['concat']-predictions['duplicated'])))
    assert err<1e-12
    np.testing.assert_array_equal(predictions['concat']>p,predictions['duplicated']>p)
    r=dict(protocol=PROTOCOL,regime_counts=np.bincount(state(c)[ok],minlength=3).tolist(),implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           m1_sha256=pins,h1_sha256=tr.SOURCE,reference_sha256=ref,
           valid=[int(z.sum()) for z in (aa,bb,cc,la,lb,ok)],adjustable=int(joined.sum()),alias_max_error=err,
           pooled=summary(t,y,p,predictions),matched=summary(t[joined],y[joined],p[joined],{k:z[joined] for k,z in predictions.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=joined,**predictions)
    print(json.dumps(r["pooled"]["scores"]))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--manifest",type=Path,default=Path("input-manifest.json"))
    a=p.parse_args()
    run(a.data,a.manifest,a.out)
