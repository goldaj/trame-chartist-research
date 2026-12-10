"""Matched USD vs gold denomination of a frozen intraday duel grammar."""
import json
import sys
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import goldnumeraire_803_719 as ref, triscope as tr
from research.token_grammar.wickchoir import summary
from research.token_grammar.minutelength_h1_814 import fit
from research.token_grammar.duelregret_h1_965 import duel,check
from research.token_grammar.duelregretdaily_d1_877 import desc
from research.trame_parallel.valid_midnight_marker import check_midnight

def word(x):
    out=[]
    for j in np.diff(x,axis=1):
        s=tuple(map(int,np.sign(j)));m=tuple(1+int(abs(z)>=.0018)+int(abs(z)>=.0045) for z in j)
        ev,z,k=duel(s,m)
        out.append((1.,sum(s)/24,sum(x!=0 for x in s)/24,sum(m)/72,z/72,*desc(ev,k,24)))
    return np.array(out)

def run(out):
    check();check_midnight(1577836800)
    root=Path(".")
    assert sha256(tr.files(root/"input","H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38)
    t,y,p,q=[dt[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and t.max()<tr.END
    bt,bp,gt,gp,pins=ref.build(root)
    grid=t[:,None]-2*tr.DAY-tr.H1*np.arange(24,-1,-1)
    usd,bok,_=ref.on_grid(grid,bt,bp,0)
    g,gok,_=ref.on_grid(grid,gt,gp,0)
    lag,lok,_=ref.on_grid(grid-7*tr.DAY,gt,gp,0)
    good=(bok&gok&lok).all(1)
    u=word(usd)
    mats=dict(usd=u,cross=word(usd-g),lagged=word(usd-lag),both=np.c_[u,word(g)])
    months=tr.month(t);pp={"base":q.copy(),**{k:q.copy() for k in mats}};used=np.zeros(len(t),bool)
    for mo in np.unique(months):
        bd=int(mo.astype("datetime64[s]").astype(int))-20*tr.DAY
        train=good&(t<bd);test=good&(months==mo)
        if train.sum()<90 or not test.any():continue
        assert t[train].max()<grid[test,-1].min()
        used|=test
        for k,m in mats.items():pp[k][test]=np.clip(q[test]+.5*fit(m,y,train,np.flatnonzero(test)),0,1)
    metrics=dict(coverage=int(good.sum()),used=int(used.sum()),reference_sha256=base,
                 matched=summary(t[used],y[used],p[used],{k:v[used] for k,v in pp.items()}) if used.sum()>=40 else None,
                 differing_usd_gold=int(((pp["cross"]>p)!=(pp["usd"]>p)).sum()),**pins)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(metrics,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=used,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
