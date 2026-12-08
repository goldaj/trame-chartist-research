"""Pre-2022 interaction of qualified bank credit and levered futures positioning."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.creditstate_d1 import archive,align,apply,evaluate,check as check_credit
from research.s3r_exotic.cotmargin_h1_272 import source,arm,check_arms
PROTOCOL="370798bbc45da33ecc602c76b6dec81484ff623c"

def design(o,begin,credit,date,release,net):
    ix,age,oc=align(o,begin)
    j,v=arm(o,np.zeros(len(o)),date,release,net)
    good=oc&(j>=0)
    a=np.c_[np.clip(age,0,90)/90,v["clock"][:,1]]
    s=credit[np.maximum(ix,0)];c=v["cotmargin"][:,3]
    ss=credit[np.maximum(ix-1,0)];cc=v["old"][:,3]
    out=dict(cross=np.c_[a,s,c,s*c],credit=np.c_[a,s],cot=np.c_[a,c],
             additive=np.c_[a,s,c],stale=np.c_[a,ss,cc,ss*cc],age=a)
    return {k:np.where(good[:,None],z,0) for k,z in out.items()},good,ix,j

def check():
    check_credit();check_arms()
    bd=np.array([0,40,120,190])*tr.DAY
    d=np.arange(20)*7*tr.DAY; rel=d+5*tr.DAY
    o=np.array([44,50,51])*tr.DAY;s=np.array([.01,.02,.03,.04]);n=np.arange(20)**2/400
    a,good,ix,j=design(o,bd,s,d,rel,n)
    assert good.all() and ix.tolist()==[1,1,1]
    s[2:]*=30;n[8:]*=40
    b,g,i,k=design(o,bd,s,d,rel,n)
    np.testing.assert_equal(g,good)
    for x in a: np.testing.assert_equal(a[x],b[x])

def run(out):
    check();data,pins=archive();date,release,net,cot_pins=source(Path("."))
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    begin=np.array([x[0] for x in data]);credit=np.array([x[2] for x in data])
    obs,ok,ix,j=design(t-tr.DAY,begin,credit,date,release[1],net)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or np.unique(ix[train]).size<8 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=apply(v,q,y,ix,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      credit_evidence_sha256=pins,cot_evidence_sha256=cot_pins,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),credit_editions=int(np.unique(ix[adj]).size),
      cot_editions=int(np.unique(j[adj]).size),pooled=summary(t,y,p,pred),
      episode=evaluate(t,y,p,{k:pred[k] for k in ("base","cross","stale","age")},ix))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
