"""Greedy phrase parser with a censored suffix."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar.breathcut_d1 import check as common_check
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="d4bbf098695ce50dab254da8b72e4a023dffda63"

def parse(word):
    phrases=set()
    suffix=()
    for symbol in word:
        suffix=suffix+(int(symbol),)
        if suffix not in phrases:
            phrases.add(suffix)
            suffix=()
    return [len(phrases)/24, max(map(len,phrases),default=0)/24,
            len(suffix)/24,sum(suffix)/24]

def glyph(x):
    return np.array([parse(w) for w in x],dtype=float)

def check():
    common_check()
    a=np.array([1,1,-1,-1,1,-1,1,-1])
    b=np.sort(a)
    assert parse(a)!=parse(b)
    assert parse(np.array([1,1]))==[1/24,1/24,1/24,1/24]
    assert len(set(map(tuple,glyph(np.zeros((3,24),int)))))==1

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=tr.take(ht,hx[:,3],t-tr.H1,tr.H1,24)
    w=np.sign(a).astype('int8')
    order=np.random.default_rng(20261207).permutation(24)
    obs=dict(cross=glyph(w),sorted=glyph(np.sort(w,axis=1)),shuffle=glyph(w[:,order]))
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.H1); ev=ok&(m==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),

                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(result["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
