"""ANCHORMARK D1: frozen forecast sensitivity to daily close marks."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1,SOURCE,read,files,month,confusion,ba
from research.s3r_d1.compass_d1 import DAY

PROTOCOL="296a888df471f1fbc2596fcddd348a70ad809166"


def record(root,n):
    folder=root/f"daily{n}"
    with np.load(folder/"private_predictions.npz",allow_pickle=False) as z:
        a={k:z[k] for k in z.files}
    h=sha256()
    for k,v in a.items():
        h.update(k.encode())
        h.update(v.tobytes())
    assert h.hexdigest()==json.loads((folder/"metrics.json").read_text())["predictions_content_sha256"]
    return a,h.hexdigest()


def marks(end,ts,p):
    want=end[:,None]-H1*np.arange(3,0,-1)
    j=np.minimum(np.searchsorted(ts,want),len(ts)-1)
    q=p[j]
    ok=np.all(ts[j]==want,axis=1)&(np.isfinite(q)&(q>0)).all(axis=1)
    return q[:,-1],np.median(q,axis=1),ok


def check():
    t=np.arange(49)*H1
    p=np.ones(len(t))
    p[21:24]=[2.,3.,5.]
    a,b,ok=marks(np.array([DAY]),t,p)
    np.testing.assert_array_equal(a,[5.])
    np.testing.assert_array_equal(b,[3.])
    np.testing.assert_array_equal(ok,[True])
    p[24:]*=41.
    x,y,v=marks(np.array([DAY]),t,p)
    for m,n in ((a,x),(b,y),(ok,v)):
        np.testing.assert_array_equal(m,n)
    keep=np.arange(49)!=22
    np.testing.assert_array_equal(marks(np.array([DAY]),t[keep],p[keep])[2],[False])


def assess(y,pp,prior):
    return {"bal_accuracy":float(ba(confusion(y,pp,prior).sum(0))),
            "brier":float(np.mean((y-pp)**2))}


def run(folder,root,out):
    check()
    a,ha=record(root,38)
    b,hb=record(root,39)
    for k in ("t","y","prior","additive"):
        np.testing.assert_array_equal(a[k],b[k])
    t,y,p0=(a[k] for k in ("t","y","prior"))
    assert len(t)==1826 and np.all(t[:-1]<t[1:]) and t.max()<int(np.datetime64("2022","s").astype(int))
    pp={"cut":a["additive"],"censor":b["hours3"]}
    baseline={k:assess(y,p,p0) for k,p in pp.items()}
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts,p,_=read("H1",folder)
    h0,m0,valid0=marks(t-DAY,ts,p)
    h1,m1,valid1=marks(t,ts,p)
    np.testing.assert_array_equal(h1>h0,y)
    ok=valid0&valid1
    mo=month(t[ok]); months=np.unique(mo)
    assert len(months)==60
    yr=t[ok].astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    draws=np.random.default_rng(20261206).integers(len(months),size=(2000,len(months)))
    result={}
    gaps={}
    for name,q in (("CC",h1>h0),("MC",h1>m0),("CM",m1>h0),("MM",m1>m0)):
        a0=q[ok]
        boot={}
        scores={}
        for k,p in pp.items():
            c=confusion(a0,p[ok],p0[ok])
            mm=np.array([c[mo==m].sum(0) for m in months])
            boot[k]=ba(mm[draws].sum(1))
            scores[k]=assess(a0,p[ok],p0[ok])
        gap=scores["cut"]["bal_accuracy"]-scores["censor"]["bal_accuracy"]
        gaps[name]=boot["cut"]-boot["censor"]
        result[name]=dict(flips=int((a0!=y[ok]).sum()),positive=float(a0.mean()),scores=scores,gap=gap,
                          gap_ci95=np.quantile(gaps[name],[.025,.975]).tolist(),
                          annual_flip={str(ay):int(((a0!=y[ok])&(yr==ay)).sum()) for ay in np.unique(yr)})
    impacts={}
    for name in ("MC","CM"):
        d=gaps[name]-gaps["CC"]
        impacts[name]=dict(effect=result[name]["gap"]-result["CC"]["gap"],
                           ci95=np.quantile(d,[.025,.975]).tolist(),
                           adjusted_ci=np.quantile(d,[.0125,.9875]).tolist())
    payload=dict(n_original=len(t),n_common=int(ok.sum()),n_valid_start=int(valid0.sum()),n_valid_end=int(valid1.sum()),
                 protocol=PROTOCOL,upstream_content_sha256={"38":ha,"39":hb},source_sha256=SOURCE,
                 numpy=np.__version__,baseline=baseline,diagnostic=result,
                 impact=impacts,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(payload,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"coverage":payload["n_common"],"diagnostic":result,"impacts":impacts}))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    run(a.data,a.root,a.out)
