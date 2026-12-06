"""GLASS: aligned Brier stability on existing forecasts only."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import ba,confusion
from research.s3r_exotic.ledger import record

PROTOCOL="1a34f5d109d4d8c458c24ead422348d402413d16"
SOURCE={
37:"99d200936841729d6b5a7a12fdc731ec0082c2ccaa5fe4a4532815206aca2c88",
54:"b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381",
67:"183cf1eb48cd4c67b5bf4adc95ddd2231f38db4fea5eae402e748db7bc68a985",
68:"df398f5b4f9679453d92c5f00959d94c43d8dbb9fa0d91f213c372b7b7077853"}
PAIRS={"cairn":("cut","pivot","arc_minute","uniform","rotated"),
       "scaled":("cut","pivot","arc_minute","cairn","scaled_uniform","scaled_noise")}
FAMILY_N=sum(len(v) for v in PAIRS.values())


def verify(reference,other):
    for k in ("t","y","prior"):
        np.testing.assert_array_equal(reference[k],other[k])


def boot(loss,g,seed):
    _,idx=np.unique(g,return_inverse=True)
    sizes=np.bincount(idx)
    sums=np.bincount(idx,weights=loss)
    rng=np.random.default_rng(seed)
    samples=rng.integers(len(sizes),size=(4000,len(sizes)))
    values=sums[samples].sum(1)/sizes[samples].sum(1)
    return dict(blocks=len(sizes),ci95=np.quantile(values,[.025,.975]).tolist(),
                lower_corrected=float(np.quantile(values,.05/FAMILY_N)))


def check():
    z=np.array([0,0,1,1,1,3,3,3,3])
    q=boot(np.zeros(len(z)),z,20261206)
    assert q["ci95"]==[0.,0.] and q["lower_corrected"]==0.
    q=boot(np.ones(len(z))*.1,z,20261206)
    np.testing.assert_allclose(q["ci95"],[.1,.1],rtol=0,atol=1e-14)
    origin=dict(t=np.arange(3),y=np.array([True,False,True]),prior=np.full(3,.5))
    verify(origin,origin)
    try:
        verify(origin,{k:v[::-1] for k,v in origin.items()})
    except AssertionError:
        pass
    else:
        raise AssertionError("permuted timestamps must be rejected")


def run(root,out):
    check()
    archives={}
    for n,h in SOURCE.items():
        a,digest=record(root,n)
        assert digest==h,n
        archives[n]=a
    main=archives[54]
    for a in archives.values():
        verify(main,a)
    np.testing.assert_array_equal(main["cut"],archives[67]["cut"])
    np.testing.assert_array_equal(main["cut"],archives[68]["cut"])
    np.testing.assert_array_equal(archives[67]["cairn"],archives[68]["cairn_original"])
    t,y,prior=(main[k] for k in ("t","y","prior"))
    assert len(t)==43800 and np.all(t[:-1]<t[1:])
    stamp=t.astype("datetime64[s]")
    months=stamp.astype("datetime64[M]").astype(int)
    years=stamp.astype("datetime64[Y]").astype(int)+1970
    assert np.unique(years,return_counts=True)[1].tolist()==[8760]*5
    p={"cut":main["cut"],"pivot":main["whole"],"arc_minute":archives[37]["minute"],
       "cairn":archives[67]["cairn"],"uniform":archives[67]["uniform"],"rotated":archives[67]["rotated"],
       "scaled":archives[68]["cairn_scaled"],"scaled_uniform":archives[68]["cairn_control"],
       "scaled_noise":archives[68]["cairn_noise"]}
    assert all(np.isfinite(v).all() and (v>=0).all() and (v<=1).all() for v in p.values())
    loss={k:(v-y)**2 for k,v in p.items()}
    result={}
    for candidate,refs in PAIRS.items():
        result[candidate]={}
        for ref in refs:
            d=loss[ref]-loss[candidate]
            m=boot(d,months,20261206)
            q=boot(d,months//3,20261207)
            annual={str(yr):float(d[years==yr].mean()) for yr in np.unique(years)}
            ny=sum(v>0. for v in annual.values())
            result[candidate][ref]=dict(delta=float(d.mean()),monthly=m,quarterly=q,annual=annual,
                                         years_favorable=int(ny),stable=bool(ny>=4 and min(m["lower_corrected"],q["lower_corrected"])>0))
    metrics=dict(protocol=PROTOCOL,inputs=SOURCE,n=len(t),numpy=np.__version__,comparisons=result,
                 implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                 scores={k:dict(brier=float(loss[k].mean()),ba=float(ba(confusion(y,v,prior).sum(0)))) for k,v in p.items()})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,indent=2,sort_keys=True)+"\n")
    for k,v in result.items():
        print(k,{name:(row["delta"],row["years_favorable"],row["stable"]) for name,row in v.items()})


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    cli=p.parse_args()
    run(cli.root,cli.out)
