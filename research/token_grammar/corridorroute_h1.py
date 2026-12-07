"""Route the frozen H1-420 pool using a multi-scale corridor state."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.factortoken_h1 import bits

from research.token_grammar import grammarpick_h1 as gp
from research.token_grammar import reentry_h1 as corridor
PROTOCOL="9b4e27b3bde0f4dc398b4748b2728cb9a6fe99a2"

def context(z):
    end=z[:,-1]
    return np.where(end<0,0,np.where(end>0,1,np.where((z!=0).any(1),2,3)))

def block(ht,hx,mt,mx,o):
    a,aa=tr.take(ht,hx[:,3],o-tr.H1,tr.H1,6)
    b,bb=tr.take(mt,mx[:,3],o-120,60,58)
    z,_=corridor.inputs(a,b)
    return context(z),aa&bb

def check():
    gp.check();corridor.check()
    states=context(np.array([[0,1],[0,-1],[1,0],[0,0]]))
    assert states.tolist()==[1,0,2,3]
    assert np.array_equal(states,context(np.array([[0,1,1],[0,-1,-1],[1,0,0],[0,0,0]])))

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    pool,ids,refs,rejected=gp.inventory(t,y,p,q)
    previous=json.loads(Path("exotic420/a/metrics.json").read_text())
    assert len(refs)==41 and refs==previous["accepted_cycles"]
    correct=(pool>p[:,None])==y[:,None]
    gp.GAIN=correct.astype(np.int8)-correct[:,[0]].astype(np.int8)
    pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    ht,hx=read("H1",folder,tr.H1)
    mt,mx=read("M1",folder,60);o=t-tr.H1
    state,ok=block(ht,hx,mt,mx,o)
    lag,lk=block(ht,hx,mt,mx,o-7*tr.DAY)
    ok&=lk
    contexts=dict(cross=state,stale=lag)
    pred={k:q.copy() for k in ("base","cross","stale","global")}
    use={k:np.zeros(len(t),int) for k in ("cross","stale","global")}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t); ix=np.arange(len(t))
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        v=np.flatnonzero(train)
        middle=t[v[len(v)*2//3]]
        c1=train&(t<middle-20*tr.H1); c2=train&(t>=middle)
        use["global"][ev]=gp.choose(c1,c2,y)
        for key,category in contexts.items():
            for s in range(4):
                sel=category==s
                use[key][sel&ev]=gp.choose(c1&sel,c2&sel,y)
        for key,selected in use.items(): pred[key][ev]=pool[ix[ev],selected[ev]]
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    repair={key:[int((~correct[:,0]&((v>p)==y)).sum()),int((correct[:,0]&((v>p)!=y)).sum())] for key,v in pred.items()}
    oracle_all=gp.oracle(y,p,pool)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,m1_sha256=pins,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                accepted_cycles=refs,rejected=rejected,oracle_all=oracle_all,contexts_counts={k:np.bincount(v[adj],minlength=4).tolist() for k,v in contexts.items()},
                oracle_eligible=gp.oracle(y[adj],p[adj],pool[adj]),repairs_damages=repair,
                routes={k:dict(Counter(np.asarray(ids)[v].tolist())) for k,v in use.items()},
                logscore_bits={key:bits(y,v) for key,v in pred.items()},pooled=summary(t,y,p,pred))
    for s in result["pooled"]["scores"].values(): assert s["ba"]<=oracle_all["ba"]+1e-12
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
