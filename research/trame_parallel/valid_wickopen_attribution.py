"""Fixed-mask diagnostic of the published D1-861 decision changes."""
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.wickopen_d1_861 import forms,tr,read

PIN="84f733b0dbfdbed596efaceec98c7783657c09c60557c2d9c6d3be982f7a49ca"

def stats(y,p,q,r,has,small):
    before=(q>p)==y;after=(r>p)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    win=after&~before; loss=before&~after
    delta=w*(win.astype(int)-loss.astype(int))
    def row(hit):
        return dict(n=int(hit.sum()),wins=int(win[hit].sum()),losses=int(loss[hit].sum()),
                    contribution=float(delta[hit].sum()))
    result=dict(pooled=row(np.ones(len(y),bool)),by_motif={},by_margin={},
                mean_abs_prob_change=float(np.abs(r-q).mean()))
    for masks in (("by_motif",has),("by_margin",small)):
        name,h=masks
        result[name]={"yes":row(h),"no":row(~h)}
        assert np.isclose(sum(a["contribution"] for a in result[name].values()),delta.sum())
    return result

def main():
    a=np.array([True,False]);p=np.array([.5,.5])
    assert stats(a,p,1-a,a,a,~a)['pooled']['contribution']==1
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,raw=read("H1",f,tr.H1)
    path=Path("experiments-local/wickopen861/a/private_predictions.npz")
    assert sha256(path.read_bytes()).hexdigest()==PIN
    with np.load(path,allow_pickle=False) as d:
        t=d['t'];assert len(t)==1826 and (t[1:]>t[:-1]).all() and t.max()<tr.END
        a,ok=forms(ts,raw,t-2*tr.DAY)
        has=a['full'][:,5]>0;assert ok.all() and has.sum()==644
        y=d['y'];p=d['prior'];q=d['base'];small=np.abs(q-p)<=.01
        out={name:stats(y,p,q,d[key],has,small) for name,key in
             (('neighbors','cross'),('ridge','ridge_full_long'))}
    print(json.dumps(dict(output=out,archive_sha256=PIN),indent=2))


if __name__=="__main__":
    main()
