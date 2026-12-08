"""Audit whether historical ranking of time blocks transfers in frozen forecasts."""
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.hourskill_d1 import weight,windows
P="23db0dbda09f2ab9f96077fd3dd71e3ac0f83eaf"

def rank_hit(a,b):
    valid=(a==a.max()).sum()==1 and (b==b.max()).sum()==1
    return (int(np.argmax(a)==np.argmax(b)),1) if valid else (0,0)

def pairs(a,b):
    d=[]
    for i,j in combinations(range(4),2):
        ca=np.sign(a[i]-a[j]);cb=np.sign(b[i]-b[j])
        if ca and cb:d.append(int(ca==cb))
    return sum(d),len(d)

def summarize(rows):
    a,b,w,q,qr=(np.array([r[i] for r in rows]) for i in range(5))
    def ratio(arma,fn):
        vals=[fn(x,y) for x,y in zip(arma,b)]
        return dict(matches=sum(v[0] for v in vals),comparable=sum(v[1] for v in vals))
    return dict(months=len(rows),top=ratio(w,rank_hit),top_rotated=ratio(np.roll(w,1,1),rank_hit),
        pairs=ratio(w,pairs),pairs_rotated=ratio(np.roll(w,1,1),pairs),
        mean_selected_skill_minus_uniform_pp=float(100*(q-b.mean(1)).mean()),
        mean_rotated_skill_minus_uniform_pp=float(100*(qr-b.mean(1)).mean()))

def check():
    a=np.arange(4);assert rank_hit(a,a)==(1,1) and rank_hit(a,a[::-1])==(0,1)
    assert rank_hit(a*0,a)==(0,0) and pairs(a,a[::-1])==(0,6)
    assert pairs(a,[1,1,2,3])==(5,5)

def run():
    check()
    prev=Path("daily380/a/metrics.json")
    m=json.loads(prev.read_text())
    dt,dref=tr.daily_record(Path("."),38)
    hd,href=tr.hourly(Path("."),54)
    assert dref==m["reference_sha256"] and href==m["hourly_reference_sha256"]
    t=dt["t"];ht,hy,hp,hq=(hd[x] for x in ("t","y","prior","cut"))
    assert max(t.max(),ht.max())<tr.END
    ix,ok=windows(ht,t-tr.DAY);pick=hq>hp;g=ht//(6*tr.H1)%4
    mo=tr.month(t);hh=tr.month(ht)
    data=[]
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int));cutoff=start-20*tr.DAY
        if (ok&(t<cutoff)).sum()<90 or not (ok&(mo==d)).any():continue
        w=weight(ht,g,hy,pick,cutoff)
        b=np.array([.5*(pick[(hh==d)&(g==k)&hy].mean()+(~pick[(hh==d)&(g==k)&~hy]).mean()) for k in range(4)])
        assert np.isfinite(b).all()
        data.append((str(d)[:4],b,w,np.average(b,weights=w),np.average(b,weights=np.roll(w,1))))
    w=np.array([r[2] for r in data])
    np.testing.assert_array_equal(np.c_[w.min(0),w.max(0)],m["weight_span"])
    f=np.load("daily380/a/private_predictions.npz");np.testing.assert_equal(f["t"],t)
    y=f["y"];p=f["prior"];a=f["cross"]>p;u=f["uniform"]>p;r=f["rotated"]>p
    return dict(cycle="D1-381",protocol=P,fit=False,source_h1=href,source_d1=dref,
      audited_metrics_hash=sha256(prev.read_bytes()).hexdigest(),
      code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      pooled=summarize(data),yearly={k:summarize([r for r in data if r[0]==k]) for k in sorted({r[0] for r in data})},
      d1_decisions_vs_uniform=int((a!=u).sum()),d1_decisions_vs_rotated=int((a!=r).sum()),
      d1_repairs_vs_uniform=int(((a==y)&(u!=y)).sum()),d1_breaks_vs_uniform=int(((a!=y)&(u==y)).sum()))

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
