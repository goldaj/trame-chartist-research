"""Cycle 02: nested ordinal encoding on the exact causal DR8 cohort."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.s3r_exotic.dr8 import H1, SOURCE, read, files, START_MONITOR, cohort, encode, probs, month, confusion, ba

PROTOCOL = "92e504a6084304bca153fb81cb56465bc66140af"


def fields(x, n):
    if n == 2080:
        return np.tile(fields(x, 4), (1, 52))
    path = np.column_stack((np.zeros(len(x)), np.cumsum(x, axis=1)))
    out = []
    for delay in ([0] if n == 4 else [0, 1, 2, 4]):
        end = 20-delay
        for w in (4, 8, 12, 21):
            past = path[:, max(0,end+1-w):end]
            now = path[:, end:end+1]
            out.append(np.sign(now-past).mean(axis=1))
    if n >= 64:
        for gap in (1, 2, 4, 8):
            for end in range(20,8,-1):
                out.append(np.sign(path[:, end]-path[:,end-gap]))
    if n == 208:
        for delay in (0, 2):
            for gap in (1, 2, 3, 5, 8, 13):
                for i in range(20,8,-1):
                    end=i-delay
                    out.append(np.sign(path[:,end]-path[:,end-gap]) if end>=gap else np.zeros(len(x)))
    a = np.column_stack(out)
    assert a.shape == (len(x),n)
    return a


def ridge(a,b,y):
    norm = np.maximum(1, a.std(axis=0))
    mean = a.mean(axis=0)
    x = np.column_stack((np.ones(len(a)), (a-mean)/norm))
    z = np.column_stack((np.ones(len(b)), (b-mean)/norm))
    fit = np.linalg.solve(x.T @ x / len(y)+np.diag([0]+[.1]*a.shape[1]), x.T @ y / len(y))
    return np.clip(z @ fit,0,1)


def check():
    x = np.stack((np.ones(20), -np.ones(20), np.zeros(20)))
    for n in (4,16,64,208,2080):
        m = fields(x,n)
        assert np.all(m[0]>=0) and np.all(m[1]<=0) and not m[2].any()
        np.testing.assert_array_equal(m, fields(5*x,n))
    np.testing.assert_array_equal(fields(x,2080)[:,:4], fields(x,4))
    np.testing.assert_array_equal(fields(x,208)[:,:64], fields(x,64))


def run(folder,out):
    check()
    assert sha256(files(folder,"H1")[0].read_bytes()).hexdigest()==SOURCE
    ts, close, vol = read("H1",folder)
    ix,k,have=cohort(ts,close,vol)
    t = ts[ix]+2*H1
    splits=[]
    for mask in (t<START_MONITOR,t>=START_MONITOR):
        sel=mask&have
        j=ix[sel]
        x=1e4*np.diff(np.log(close[j[:,None]+np.arange(-20,1)]),axis=1)
        splits.append((x, close[k[sel]]>close[j],t[sel],vol[k[sel]]>0))
    (x,y,_,_),(z,yz,tz,available)=splits
    assert (len(y),len(yz))==(60779,17520)
    rate=float(y.mean())
    shock=lambda h: np.where(h==8,8,h//4)
    candidates={
        "constant": np.full(len(z),rate),
        "current_sign":probs((x[:,-1]>0).astype(int),y,(z[:,-1]>0).astype(int),rate)[0],
        "shock_sign":probs(shock(encode(x)),y,shock(encode(z)),rate)[0],
        "ridge20":ridge(x,z,y),
    }
    for n in (4,16,64,208,2080):
        candidates["orbit"+("foil208" if n==2080 else str(n))]=ridge(fields(x,n),fields(z,n),y)
    candidates["orbit64_reversed"]=ridge(fields(x[:,::-1],64),fields(z[:,::-1],64),y)
    mo,g=np.unique(month(tz),return_inverse=True)
    draws=np.random.default_rng(20261206).integers(len(mo),size=(2000,len(mo)))
    results={}
    boot={}
    for k,p in candidates.items():
        c=confusion(yz,p,rate)
        block=np.array([c[g==i].sum(axis=0) for i in range(len(mo))])
        boot[k]=ba(block[draws].sum(axis=1))
        results[k]={"ba":float(ba(c.sum(axis=0))),"brier":float(np.mean((p-yz)**2)),
                    "ci95":np.quantile(boot[k],[.025,.975]).tolist(),
                    "ba_target_volume_positive":float(ba(c[available].sum(axis=0)))}
    diffs={k:np.quantile(boot["orbit208"]-boot[k],[.025,.975]).tolist() for k in ("ridge20","current_sign","orbitfoil208")}
    pred={"label_ts":tz,"y":yz,**candidates}
    h=sha256()
    for k,v in pred.items():
        h.update(k.encode())
        h.update(v.tobytes())
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"private_predictions.npz",**pred)
    report=dict(protocol=PROTOCOL,source_sha256=SOURCE,train_n=len(y),monitor_n=len(yz),months=len(mo),
                scores=results,orbit208_deltas_ci95=diffs,train_prior=rate,numpy=np.__version__,
                code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),predictions_content_sha256=h.hexdigest())
    (out/"metrics.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n")
    for k,r in results.items():
        print(f"{k:20} {r['ba']*100:.3f}% Brier {r['brier']:.6f}")
    print(diffs)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--data",type=Path,default=Path("input"))
    p.add_argument("--out",type=Path,required=True)
    args=p.parse_args()
    run(args.data,args.out)
