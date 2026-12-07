"""Predeclared daily transfer of WICKCHOIR."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import bars,check,read,summary,take,DAY,END

PROTOCOL="039e5e39605c3900ca4899777693939c746dcfef"

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    o=t-DAY
    assert len(t)==1826 and t.max()<END
    ht,hx=read("H1",folder,3600)
    dt,dx=bars(ht,hx,DAY,3600)
    # Epoch Thursday; shift by 3d so Monday UTC aligns at a multiple of 7d.
    wt,wx=bars(dt+3*DAY,dx,7*DAY,DAY)
    wt=wt-3*DAY
    assert ((wt//DAY+3)%7==0).all()
    a,aa=take(ht,hx,o,3600,24)
    lag_a,la=take(ht,hx,o-7*DAY,3600,24)
    b,bb=take(dt,dx,o,DAY,7)
    lag_b,lb=take(dt,dx,o-7*DAY,DAY,7)
    c,cc=take(wt,wx,o,7*DAY,4,True)
    ok=aa&bb&cc&la&lb
    basic=np.c_[a,b,c]
    obs=dict(fine=a,native=b,coarse=c,concat=basic,cross=np.c_[basic,a*b,a*c,b*c],
             shift=np.c_[basic,lag_a*b,lag_a*c,lag_b*c],duplicated=np.tile(basic/np.sqrt(2),2))
    predictions={k:q.copy() for k in ("base",*obs)}
    month=tr.month(t)
    joined=np.zeros(len(t),bool)
    for m in np.unique(month):
        cut=int(m.astype("datetime64[s]").astype(int))
        trn=ok&(t<cut-20*DAY)
        ev=ok&(month==m)
        if trn.sum()<90 or not ev.any(): continue
        joined|=ev
        for k,v in obs.items(): predictions[k][ev]=tr.fit(v,q,y,trn,ev)
    assert joined.any() and all(np.array_equal(z[~joined],q[~joined]) for z in predictions.values())
    err=float(np.max(np.abs(predictions['concat']-predictions['duplicated'])))
    assert err<1e-12
    np.testing.assert_array_equal(predictions['concat']>p,predictions['duplicated']>p)
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,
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
    a=p.parse_args()
    run(a.data,a.out)
