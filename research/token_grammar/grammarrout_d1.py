"""A chronological four-context selector over a frozen, aligned archive pool."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.factortoken_h1 import bits

PROTOCOL="a1649795126c55ec5e7854bc625e731be0174639"

def same(a,b):
    return a.dtype==b.dtype and a.shape==b.shape and a.tobytes()==b.tobytes()

def inventory(t,y,p,q):
    seen={sha256((q>p).tobytes()).hexdigest()}
    choices=[q]; ids=[0]; refs=[]; rejected=Counter()
    for i in range(1,335):
        root=Path(f"daily{i:02}")
        options=(root/"private_predictions.npz",root/"a/private_predictions.npz")
        f=next((x for x in options if x.is_file()),None)
        if f is None: rejected["missing_archive"]+=1; continue
        with np.load(f,allow_pickle=False) as z:
            fields={"t":t,"y":y,"prior":p,"base":q}
            if not all(k in z.files for k in (*fields,"cross")):
                rejected["missing_fields"]+=1;continue
            bad=[k for k,v in fields.items() if not same(z[k],v)]
            if bad: rejected["unaligned_"+",".join(bad)]+=1;continue
            a=z["cross"]
            if a.shape!=q.shape or a.dtype.kind!="f" or not np.isfinite(a).all() or a.min()<0 or a.max()>1:
                rejected["invalid_cross"]+=1;continue
            key=sha256((a>p).tobytes()).hexdigest()
            if key in seen: rejected["identical_decisions"]+=1;continue
            seen.add(key);choices.append(a); ids.append(i)
            refs.append(dict(cycle=i,file_sha256=sha256(f.read_bytes()).hexdigest(),decisions_sha256=key))
    return np.column_stack(choices),ids,refs,dict(rejected)

def context(a):
    sign=a.sum(1)>0
    vol=np.abs(a)
    ratio=2*vol[:,-24:].sum(1)/np.maximum(vol[:,:48].sum(1),1e-14)
    return sign,ratio

def choose(c1,c2,y):
    if min(c1.sum(),c2.sum())<25: return 0
    def gain(mask):
        z=y[mask]
        if z.all() or not z.any(): return np.zeros(GAIN.shape[1])
        w=np.where(z,.5/z.sum(),.5/(~z).sum())
        return (w[:,None]*GAIN[mask]).sum(0)
    first,second=gain(c1),gain(c2)
    k=int(first.argmax())
    return k if first[k]>0 and second[k]>0 else 0

def check():
    global GAIN
    y=np.tile([False,True],60)
    c=np.arange(len(y))<60
    GAIN=np.column_stack([np.zeros(len(y)),np.ones(len(y))])
    assert choose(c,~c,y)==1
    GAIN[~c,1]=-1
    assert choose(c,~c,y)==0
    t=np.arange(100)*tr.H1
    x=np.exp(np.cumsum(np.sin(np.arange(100))*.004))
    o=t[[90]]
    a,ok=tr.take(t,x,o,tr.H1,72)
    x[91:]*=30
    b,k=tr.take(t,x,o,tr.H1,72)
    assert ok.all() and k.all()
    np.testing.assert_array_equal(a,b)

def oracle(y,p,pool):
    decisions=pool>p[:,None]
    correct=decisions==y[:,None]
    o=correct.any(1)
    assert (o[:,None]>=correct).all()
    return dict(ba=float(.5*(o[y].mean()+o[~y].mean())),
                repairable=int((o&~correct[:,0]).sum()),
                disagree=int((decisions!=decisions[:,[0]]).any(1).sum()))

def main(out):
    global GAIN
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    pool,ids,refs,rejected=inventory(t,y,p,q)
    assert len(ids)>1
    correct=(pool>p[:,None])==y[:,None]
    GAIN=correct.astype(np.int8)-correct[:,[0]].astype(np.int8)
    ht,hx=read("H1",folder,tr.H1)
    o=t-tr.DAY
    paths,ok=tr.take(ht,hx[:,3],o,tr.H1,72)
    lag,lk=tr.take(ht,hx[:,3],o-7*tr.DAY,tr.H1,72)
    ok&=lk
    contexts=dict(cross=context(paths),stale=context(lag))
    pred={k:q.copy() for k in ("base","cross","stale","global")}
    use={k:np.zeros(len(t),int) for k in ("cross","stale","global")}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t); ix=np.arange(len(t))
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        v=np.flatnonzero(train)
        middle=t[v[len(v)*2//3]]
        c1=train&(t<middle-20*tr.DAY); c2=train&(t>=middle)
        use["global"][ev]=choose(c1,c2,y)
        for key,(sgn,r) in contexts.items():
            state=2*sgn.astype(int)+(r>np.median(r[train]))
            for s in range(4):
                sel=state==s
                use[key][sel&ev]=choose(c1&sel,c2&sel,y)
        for key,selected in use.items(): pred[key][ev]=pool[ix[ev],selected[ev]]
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    repair={key:[int((~correct[:,0]&((v>p)==y)).sum()),int((correct[:,0]&((v>p)!=y)).sum())] for key,v in pred.items()}
    oracle_all=oracle(y,p,pool)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                accepted_cycles=refs,rejected=rejected,oracle_all=oracle_all,
                oracle_eligible=oracle(y[adj],p[adj],pool[adj]),repairs_damages=repair,
                routes={k:dict(Counter(np.asarray(ids)[v].tolist())) for k,v in use.items()},
                logscore_bits={key:bits(y,v) for key,v in pred.items()},pooled=summary(t,y,p,pred))
    for s in result["pooled"]["scores"].values(): assert s["ba"]<=oracle_all["ba"]+1e-12
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
