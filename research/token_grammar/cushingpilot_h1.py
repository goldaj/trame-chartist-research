"""H1-676: conservative first-edition Cushing release pilot."""
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="a62fd2b8f823c2cf4b473fede36a756644e013d2"
MANIFEST="2211b549e55b628859e81cf3cad615fe5aa1075a37767b1e0747521874892e1f"
def map_editions(o,rows):
    g=np.array([int(datetime.fromisoformat(r["first_safe_hour"]).timestamp()) for r in rows])
    assert np.all(np.diff(g)>72*tr.H1)
    se=np.searchsorted(g,o,side="right")-1
    idx=np.maximum(se,0);hours=(o-g[idx])/tr.H1
    mask=(se>=0)&(hours<72)
    assert np.all(hours[mask]>=0)
    level=np.log([r["cushing"]["ratio"]/r["national"]["ratio"] for r in rows])
    cap=[(r["cushing"]["capacity"],r["national"]["capacity"]) for r in rows]
    rebase=np.zeros(len(rows),bool);available=rebase.copy();ch=level*0
    for j in range(1,len(rows)):
        if rows[j]["release"][:4]==rows[j-1]["release"][:4]:
            rebase[j]=cap[j]!=cap[j-1]
            available[j]=not rebase[j]
            if available[j]:ch[j]=level[j]-level[j-1]
    return mask,idx,np.clip(hours/72,0,1),rebase[idx],available[idx],level[idx],ch[idx]
def check():
    def item(release,first,cap):
        return dict(release=release,first_safe_hour=first,cushing=dict(ratio=.6,capacity=cap),national=dict(ratio=.5,capacity=100))
    dates=["2020-06-03","2020-06-10"]
    rows=[item(d,d+"T00:00:00+00:00",80+j) for j,d in enumerate(dates)]
    g=int(datetime.fromisoformat(rows[0]["first_safe_hour"]).timestamp())
    ok,i,h,r,av,l,d=map_editions(g+tr.H1*np.array([-1,0,71,72,168]),rows)
    assert ok.tolist()==[False,True,True,False,True] and r[-1] and not av[-1] and d[-1]==0
def matched(y,p,pred,groups):
    names=tuple(pred);k=len(names);ug=np.unique(groups)
    out=np.stack([np.stack([[(v[p0]>p[p0])&y[p0],(v[p0]<=p[p0])&~y[p0]] for v in pred.values()]).sum(2)
                  for g in ug for p0 in (groups==g,)])
    n=np.array([[y[groups==g].sum(),(~y[groups==g]).sum()] for g in ug])
    def score(num,den):return (num/den[...,None,:]).mean(-1)
    ba=score(out.sum(0),n.sum(0));gen=np.random.default_rng(20261208)
    u=gen.integers(len(ug),size=(2000,len(ug)));draw=score(out[u].sum(1),n[u].sum(1))
    i=names.index("cross")
    return dict(n=len(y),editions=len(ug),ba=dict(zip(names,ba.tolist())),
        brier={j:float(np.mean((v-y)**2)) for j,v in pred.items()},
        paired={j:dict(delta=float(ba[i]-ba[k]),ci95=np.quantile(draw[:,i]-draw[:,k],[.025,.975]).tolist())
                for k,j in enumerate(names) if j!="cross"})
def run(out,mfile):
    check();assert sha256(mfile.read_bytes()).hexdigest()==MANIFEST
    rows=json.loads(mfile.read_text())["editions"];assert len(rows)==22
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"));y=y.astype(bool)
    assert len(t)==43800 and t.max()<tr.END
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",f,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    back=np.clip(100*(x[:,-1,3]-x[:,-4,3]),-5,5)
    valid,idx,age,rebase,delta,level,d=map_editions(t-tr.H1,rows);valid&=ok
    basic=np.c_[age,rebase,delta,back]
    fs=dict(cross=np.c_[basic,level,d,level*back],add=np.c_[basic,level,d],clock=basic)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=valid&(t<start-20*tr.H1);ev=valid&(mo==month)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,macro_sha256=MANIFEST,coverage=int(valid.sum()),
      rebased_test=int((adj&rebase).sum()),available_delta_test=int((adj&delta).sum()),adjustable=int(adj.sum()),
      matched=matched(y[adj],p[adj],{k:v[adj] for k,v in pred.items()},idx[adj]),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]),Path(sys.argv[2]))
