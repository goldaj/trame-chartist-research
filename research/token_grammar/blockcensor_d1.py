from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.blockprosody_h1 import PIN,parse,H
PROTOCOL="87356ab85033552a85d7b541657da7dba835af01"
def features(end,he,arr):
    g=end*1000
    j=np.searchsorted(arr,g,"left")-1
    k=j.clip(16);a=k[:,None]-np.arange(16,-1,-1)
    d=np.diff(arr[a],axis=1)
    age=g-arr[k]
    ok=(j>=16)&(age>=0)&(age<=3*H)&(g<=arr[-1])
    ok&=(np.diff(he[a],axis=1)==1).all(1)&((d>=0)&(d<=3*H)).all(1)
    prev=(d<d[:,-1,None]).mean(1)
    current=(d<age[:,None]).mean(1)
    return age.clip(0,3*H)/(3*H),d.mean(1)/(3*H),prev,current,ok
def check():
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
    hh=np.arange(23);aa=np.arange(23)*1200*1000;aa[-1]+=2400000;end=np.array([25020,26700])
    v=features(end,hh,aa)
    assert v[-1].all() and v[-2].tolist()==[0.,1.]
    u=features(end,hh,np.r_[aa[:-1],aa[-1]+500000])
    for q,r in zip(v,u):np.testing.assert_equal(q,r)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end)
    raw=Path("exotic393/private/tape.csv").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    g,amb=parse(raw);assert not amb and len(g)==72693
    he=np.array(sorted(g));arr=np.array([g[k] for k in he]);assert (np.diff(arr)>=0).all()
    age,d,pr,z,has=features(end,he,arr);ok&=has
    b=np.round(a[:,:,3]-a[:,:,0],12)
    eff=b.sum(1)/np.maximum(abs(b).sum(1),1e-14)
    m=np.c_[age,d,pr,eff]
    obs=dict(cross=np.c_[m,z,z*eff],rotate=np.c_[m,pr,pr*eff],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      arrival_sha256=PIN,rank_under_all=int((z[adj]==0).sum()),rank_above_all=int((z[adj]==1).sum()),
      differing_word_vs_rotate=int((z[adj]!=pr[adj]).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred),support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
