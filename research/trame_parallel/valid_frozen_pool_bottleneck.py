"""A fixed pool of recent primary forecasts. Strictly retrospective diagnostics, no retuning."""
import json,numpy as np
from pathlib import Path
DEFAULT={"H":["h1316a","h1317a","h1318a","h1319a","h1320a","h1321a","h1322a","h1323a","h1324a","h1325a","h1326a"],"D":["d1215a","d1216a","d1217a","d1218a","d1219a","d1220a","d1221a","d1222a","d1223a","d1224a"]}
EPOCH=int(np.datetime64("2018-01-01","s").astype("int64"))
END=int(np.datetime64("2022-01-01","s").astype("int64"))
def rate(y,a):
    return float((a[y].mean()+(~a[~y]).mean())/2)
def split(y,a,b):
    ca=a==y;cb=b==y
    return {"fixes":int((ca&~cb).sum()),"new_errors":int((~ca&cb).sum()),"ba":rate(y,a)}
def run(paths,horizon):
    ts=[];vals=[]
    for f in paths:
        d=np.load(Path(f)/"private_predictions.npz")
        ts.append((d["t"],d["y"],d["prior"],d["base"]))
        vals.append(d["cross"])
    t,y,p,b=ts[0];y=y.astype(bool)
    for row in ts[1:]:
        assert all(np.array_equal(a,b) for a,b in zip(ts[0],row)), "freeze mismatch"
    assert np.all(np.diff(t)>0) and t.max()<END
    votes=np.column_stack([b,*vals]);label=votes>p[:,None];base=label[:,0]
    repair=(y!=base)&np.any(label[:,1:]==y[:,None],1)
    oracle=np.where(repair,y,base)
    exclusive=[int((repair&(label[:,j]==y)&((label[:,1:]==y[:,None]).sum(1)==1)).sum()) for j in range(1,label.shape[1])]
    z=np.r_[np.zeros((1,label.shape[1])),np.cumsum((label==y[:,None])&y[:,None],axis=0)]
    n=np.r_[np.zeros((1,label.shape[1])),np.cumsum((label==y[:,None])&~y[:,None],axis=0)]
    sy=np.r_[0,np.cumsum(y)]
    adj1=np.searchsorted(t,t-90*86400,side="left")
    adj2=np.searchsorted(t,t-horizon,side="left")
    wp=np.maximum(1,sy[adj2]-sy[adj1]);wn=np.maximum(1,(adj2-adj1)-wp)
    value=(z[adj2]-z[adj1])/wp[:,None]+(n[adj2]-n[adj1])/wn[:,None]
    pick=np.argmax(value,axis=1)
    avg=votes.mean(1)>p;prior_votes=label[:,1:].sum(1)
    majority=np.where(prior_votes*2==len(paths),base,prior_votes*2>len(paths))
    route=label[np.arange(len(y)),pick];sel=t>=EPOCH
    assert y[sel].any() and (~y[sel]).any() and np.all(adj2[sel]>adj1[sel]) and (t[adj2[sel]-1]+horizon<t[sel]).all()
    return dict(n=len(t),parents=paths,reported_errors=int((y!=base).sum()),base=rate(y,base),repairable=int(repair.sum()),oracle_ba=rate(y,oracle),
        exclusive_repair_by_primary=dict(zip(paths,exclusive)),disagree=int((label[:,1:]!=base[:,None]).any(1).sum()),
        forward_period=dict(n=int(sel.sum()),base=rate(y[sel],base[sel]),oracle_ba=rate(y[sel],oracle[sel]),
            score={k:split(y[sel],a[sel],base[sel]) for k,a in (("average",avg),("majority",majority),("trailing_90d",route))},
            route_used_base=int((pick[sel]==0).sum())))
if __name__=="__main__":
    print(json.dumps({k:run(v,3600 if k=="H" else 86400) for k,v in DEFAULT.items()},indent=2,sort_keys=True))
